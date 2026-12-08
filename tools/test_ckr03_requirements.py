import json
from copy import deepcopy
import unittest

from common import ROOT_DIR
from extract_recipe_metadata import build_projection, serialize, snapshot_bytes
from experiment_ckr03_requirements import FIXTURE, EXPECTED, explain, evaluate


class CKR03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
        cls.expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
        cls.commit = cls.fixture["source_commit"]
        cls.projection = build_projection(ROOT_DIR, cls.commit)

    def read(self, path):
        return snapshot_bytes(ROOT_DIR, self.commit, path)

    def test_reserved_and_provenance(self):
        before = serialize(self.projection)
        fixture = deepcopy(self.fixture)
        result = explain(self.projection, fixture, self.read)
        checks = evaluate(result, self.expected)
        self.assertEqual(len(result), 6)
        self.assertEqual(len(checks), 28)
        self.assertTrue(all(c["passed"] for c in checks))
        for r in result:
            lines = self.read(r["source"]["path"]).decode("utf-8-sig").splitlines()
            covered = {p for a in r["assertions"] for p in a["positions"]}
            opaque = {e["position"] for e in r["opaque"]}
            self.assertFalse(covered & opaque)
            self.assertEqual(covered | opaque, set(range(r["occurrences"])))
            for a in r["assertions"]:
                self.assertTrue(a["evidence"])
                for e in a["evidence"]:
                    self.assertEqual(lines[e["line"]-1], e["text"])
        self.assertEqual(before, serialize(self.projection))
        self.assertEqual(fixture, self.fixture)
        self.assertEqual(result, explain(self.projection, fixture, self.read))

    def reject(self, mutation):
        fixture = deepcopy(self.fixture)
        mutation(fixture)
        with self.assertRaises(ValueError):
            explain(self.projection, fixture, self.read)

    def test_wrong_projection(self):
        self.reject(lambda f: f.update(projection_sha256="0"*64))

    def test_wrong_position(self):
        self.reject(lambda f: f["cases"][0].update(positions=[99999]))

    def test_overlap(self):
        def change(f):
            c = deepcopy(f["cases"][0])
            c["id"] = "duplicate"
            f["cases"].append(c)
        self.reject(change)

    def test_wrong_evidence(self):
        self.reject(lambda f:f["cases"][0]["evidence"][0].update(text="inventado"))

    def test_wrong_reference(self):
        self.reject(lambda f:f["cases"][1]["reference"].update(id="PLA-9999"))

    def test_incompatible_unit(self):
        self.reject(lambda f:f["cases"][-1]["allocation"]["parts"][0].update(unit="g"))

    def test_wrong_partial_amount(self):
        self.reject(lambda f:f["cases"][-1]["allocation"]["parts"][0].update(value="300"))

    def test_unknown_parts_cannot_gain_quantities(self):
        self.reject(lambda f:f["cases"][1]["allocation"].update(parts=[{"value":"10"}]))

    def test_condition_not_in_source(self):
        self.reject(lambda f:f["cases"][2]["tree"]["conditions"][0].update(text="si hay sal"))
