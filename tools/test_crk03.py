"""Contrastes reservados y negativos de CRK-03."""
from copy import deepcopy
from pathlib import Path
import unittest

from common import ROOT_DIR
from experiment_crk03 import build, query, occurrences, digest, catalog
from extract_recipe_metadata import snapshot_bytes, build_projection
from build_recipe_index import serialize
from unittest.mock import patch

BASE = "ad9295bbfed7e263ada2d7a3b64c57ccbbf16e69"


class CRKTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = build(ref=BASE)

    def consult(self, identity, category="documento"):
        return query(self.view, identity, category, BASE)

    def test_inventory_and_determinism(self):
        v = self.view
        self.assertEqual(serialize(v), serialize(build(ref=BASE)))
        self.assertEqual(tuple(v["inventory"][k] for k in ("receta","tecnica","plantilla","recipe_to_document")), (590,52,33,707))
        for key, edge in v["occurrences"].items():
            self.assertIn(key, v["index"][edge["source_id"]]["outgoing"])
            self.assertIn(key, v["index"][edge["target_id"]]["incoming"])
        for direction in ("incoming","outgoing"):
            keys = [k for index in v["index"].values() for k in index[direction]]
            self.assertEqual(sorted(keys), sorted(v["occurrences"]))
        self.assertEqual(v["inventory"]["pairs"], len({(e["source_id"],e["target_id"]) for e in v["occurrences"].values()}))

    def test_reserved_sources(self):
        for rid, target, line in [("REC-0034","TEC-0009",123),("REC-0034","PLA-0005",124),
                                  ("REC-0065","TEC-0004",86),("REC-371","TEC-0030",74)]:
            group = next(g for g in self.consult(rid,"receta")["outgoing"] if g["descriptor"]["id"] == target)
            e = next(e for e in group["occurrences"] if e["source_location"]["start_line"] == line)
            raw = snapshot_bytes(ROOT_DIR, BASE, self.view["nodes"][rid]["path"])
            self.assertEqual(e["evidence"], raw.decode("utf-8-sig").splitlines()[line-1])
            self.assertEqual(digest(raw), self.view["nodes"][rid]["sha256"])
            self.assertEqual(e["target_id"],target)

    def test_no_reciprocity_and_duplicates(self):
        result = self.consult("PLA-0213")
        self.assertEqual(result["incoming"], [])
        self.assertTrue({"REC-0158","REC-0252"} <= {g["descriptor"]["id"] for g in result["outgoing"]})
        teriyaki = self.consult("PLA-0012")
        self.assertEqual(teriyaki["counts"]["incoming"], {"groups":2,"occurrences":3})
        self.assertEqual({g["descriptor"]["id"] for g in teriyaki["incoming"]}, {"REC-0009","REC-362"})
        self.assertNotEqual(self.view["nodes"]["REC-0023"]["path"],self.view["nodes"]["REC-0071"]["path"])
        curry = self.consult("REC-0023","receta")
        group = next(g for g in curry["outgoing"] if g["descriptor"]["id"]=="TEC-0004")
        self.assertEqual(len(group["occurrences"]),4)
        self.assertEqual({e["source_location"]["start_line"] for e in group["occurrences"]},{22,150,330,515})

    def test_empty_and_unknown(self):
        self.assertEqual(self.consult("REC-NO-EXISTE")["status"],"unknown_id")
        self.assertEqual(self.consult("REC-0034")["status"],"wrong_type")
        empty = next(i for i,n in self.view["nodes"].items() if n["tipo"]!="receta" and not any(self.view["index"][i].values()))
        self.assertEqual(self.consult(empty)["status"],"empty")

    def test_snapshot_and_digest(self):
        self.assertEqual(query(self.view,"PLA-0012","documento","0"*40)["status"],"incompatible_snapshot")
        checksum = digest(serialize(self.view).encode())
        altered = deepcopy(self.view)
        altered["nodes"]["PLA-0012"]["sha256"] = "0"*64
        self.assertEqual(query(altered,"PLA-0012","documento",BASE,checksum)["status"],"incompatible_snapshot")
        self.assertEqual(query(self.view,"PLA-0012","documento",BASE,checksum)["status"],"ok")

    def test_negatives_without_canonical_changes(self):
        nodes = {"T":{"id":"T","tipo":"tecnica","path":"tech.md"},
                 "R":{"id":"R","tipo":"receta","path":"recipe.md"}}
        sources = {"T":b"# A\n[x](recipe.md) [y](recipe.md)\n[x](missing.md)\n[x](noid.md)\n[x](https://example.com)\n[x](#a)\n```\n[x](recipe.md)\n```\n", "R":b"# R\n"}
        edges, diagnostics = occurrences(nodes,sources,{"tech.md":"T","recipe.md":"R"},
                                        {"tech.md","recipe.md","noid.md"},{"R":[]})
        self.assertEqual(len(edges),2)
        self.assertEqual({e["ordinal"] for e in edges},{0,1})
        self.assertEqual({d["reason"] for d in diagnostics},{"unresolved","missing_identity"})
        with self.assertRaisesRegex(ValueError,"Conflicto ID/ruta"):
            occurrences(nodes,sources,{"tech.md":"T","recipe.md":"T"},
                        {"tech.md","recipe.md","noid.md"},{"R":[]})
        projection = build_projection(ROOT_DIR, BASE)
        # A duplicate ID outside the scope must also prevent ambiguous lookup.
        original = snapshot_bytes
        target = "12_Plantillas/02_Salsas/salsa_teriyaki_base.md"
        with patch("experiment_crk03.snapshot_bytes", side_effect=lambda root,commit,path:
                   original(root,commit,path).replace(b"PLA-0012",b"PLA-0002",1) if path==target else original(root,commit,path)):
            with self.assertRaisesRegex(ValueError,"duplicada"):
                catalog(ROOT_DIR, BASE, projection)
