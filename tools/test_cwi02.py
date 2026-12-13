"""Ocho escenarios prospectivos CWI-01; ninguna escritura personal."""
from copy import deepcopy
import unittest

from experiment_cwi02 import BASE, SOURCES, catalog, propose, review


class CWI02Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = catalog()
        assert len(cls.sources) == 6

    def setUp(self):
        self.plan = [dict(id="a", recipe="REC-0157", factor="1", commit=BASE,
                          path=SOURCES["REC-0157"][0]),
                     dict(id="b", recipe="REC-0178", factor="1", commit=BASE,
                          path=SOURCES["REC-0178"][0])]
        self.sel = [dict(entry="a", position=6), dict(entry="b", position=5)]
        self.groups = [dict(members=[["a", 6], ["b", 5]], lots=["L"],
                            confirmed=True, identity="ajo", unit="dientes",
                            state="ingrediente_preparacion", inventory_complete=True)]
        self.lots = [dict(id="L", identity="ajo", quantity="1", unit="dientes",
                          state="ingrediente_preparacion", confirmed=True)]

    def run_case(self, sources=None, snapshot="s1"):
        return propose(self.plan, self.sel, self.groups, self.lots,
                       self.sources if sources is None else sources, snapshot)

    def test_t01_sum_and_provenance(self):
        result = self.run_case()["groups"][0]
        self.assertEqual((result["requirement"], result["balance"]), ("4", "3"))
        self.assertEqual([(r["recipe_id"], r["position"], r["start_line"]) for r in
                          result["contributions"]], [("REC-0157", 6, 40), ("REC-0178", 5, 39)])
        self.assertTrue(all(r["commit"] == BASE and len(r["sha256"]) == 64 for r in result["contributions"]))

    def test_t02_repeat_recipe_partial(self):
        self.plan[1] = dict(self.plan[0], id="b")
        self.sel[1]["position"] = 6
        self.groups[0]["members"][1][1] = 6
        self.assertEqual(self.run_case()["groups"][0]["requirement"], "4")
        self.sel.append(dict(self.sel[0]))
        with self.assertRaises(ValueError):
            self.run_case()

    def test_t03_identity_state(self):
        self.groups[0]["confirmed"] = False
        self.assertIsNone(self.run_case()["groups"][0]["balance"])
        self.groups[0]["confirmed"] = True
        self.lots[0]["state"] = "cocido"
        self.assertEqual(self.run_case()["groups"][0]["reason"], "lote_no_comparable")
        self.groups[0]["identity"] = "otro"
        self.assertIsNone(self.run_case()["groups"][0]["requirement"])

    def test_t04_range_unit(self):
        self.sel = [dict(entry="a", position=8)]
        self.groups = [dict(self.groups[0], members=[["a", 8]], identity="caldo-pollo", unit="ml", lots=[])]
        result = self.run_case()["groups"][0]
        self.assertEqual(result["reason"], "cantidad_no_exacta")
        self.assertIsNone(result["balance"])
        self.setUp()
        self.lots[0]["unit"] = "g"
        self.assertIsNone(self.run_case()["groups"][0]["balance"])

    def test_t05_unknown_and_zero(self):
        self.groups[0].update(lots=[], inventory_complete=False)
        self.assertIsNone(self.run_case()["groups"][0]["balance"])
        self.groups[0]["inventory_complete"] = True
        self.assertIsNone(self.run_case()["groups"][0]["balance"])
        self.groups[0]["zero_confirmed"] = True
        self.assertEqual(self.run_case()["groups"][0]["balance"], "4")

    def test_t06_duplicate_and_excess(self):
        self.lots[0]["quantity"] = "5"
        self.assertEqual(self.run_case()["groups"][0]["balance"], "0")
        self.groups[0]["lots"] = ["L", "L"]
        with self.assertRaises(ValueError):
            self.run_case()
        self.groups[0]["lots"] = ["L"]
        self.groups[0]["members"] = [["a", 6]]
        self.groups.append(dict(self.groups[0], members=[["b", 5]]))
        with self.assertRaises(ValueError):
            self.run_case()

    def test_t07_stale_and_free(self):
        from experiment_cwi02 import pinned
        stale = catalog(current=lambda p: pinned(p) + b"\n")
        self.assertEqual(stale, {})
        self.assertIsNone(self.run_case(stale)["groups"][0]["balance"])
        self.plan[0]["factor"] = "2"
        self.assertIsNone(self.run_case()["groups"][0]["balance"])
        self.plan[0].pop("recipe")
        self.assertTrue(self.run_case()["diagnostics"])

    def test_t08_reproducible_invalidation(self):
        original = deepcopy([self.plan, self.sel, self.groups, self.lots, self.sources])
        a = self.run_case()
        self.assertEqual(a, self.run_case())
        self.assertEqual(review(a, self.run_case()), "reviewable")
        self.assertEqual(review(a, self.run_case(snapshot="s2")), "invalidated")
        self.assertEqual(review(a, self.run_case(), cancelled=True), "cancelled")
        self.assertEqual(original, [self.plan, self.sel, self.groups, self.lots, self.sources])
        self.lots[0]["quantity"] = "2"
        self.assertEqual(review(a, self.run_case()), "invalidated")


if __name__ == "__main__":
    unittest.main()
