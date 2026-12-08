"""Regresiones de vigencia y abstención de CKR-04A."""
from copy import deepcopy
import hashlib
import unittest

from experiment_ckr04a_view import render, select


class LocalViewTests(unittest.TestCase):
    def setUp(self):
        self.raw = b"# Original <script>"
        source = {"path": "recipe.md", "sha256": hashlib.sha256(self.raw).hexdigest(), "commit": "old"}
        self.record = {"id": "REC-1", "title": "Original", "source": source}
        self.baseline = {"contract_version": "1", "extractor_version": "1", "stage": "test", "recipes": [self.record]}
        self.current = deepcopy(self.baseline)
        self.current["recipes"][0]["source"]["commit"] = "new"
        self.report = {"results": [{"recipe_id": "REC-1", "source": source, "occurrences": 2, "opaque": [{}],
                                    "assertions": [{"key": "R1", "text": "Revisado", "evidence": [{"line": 1, "text": "<script>"}]}]}]}

    def choose(self, read=None):
        return select("REC-1", self.current, self.baseline, self.report, read or (lambda path: self.raw))

    def test_commit_only_change_and_escape(self):
        self.assertIsNone(self.choose()[2])
        result = render("REC-1", self.current, self.baseline, self.report, lambda path: self.raw)
        self.assertIn("1 de 2", result)
        self.assertIn("&lt;script&gt;", result)
        self.assertNotIn("<script>", result)

    def test_source_bytes_changed(self):
        self.assertIsNone(self.choose(lambda path: b"changed")[1])

    def test_projection_changed(self):
        self.current["recipes"][0]["title"] = "Changed"
        self.assertIsNone(self.choose()[1])

    def test_schema_changed(self):
        self.current["extractor_version"] = "2"
        self.assertIsNone(self.choose()[1])

    def test_absence(self):
        self.current["recipes"] = []
        self.assertEqual(self.choose()[2], "Receta ausente")

    def test_unreviewed(self):
        self.report["results"] = []
        self.assertEqual(self.choose()[2], "Sin explicación revisada")

    def test_missing_source(self):
        def read(path):
            raise FileNotFoundError(path)
        self.assertIsNone(self.choose(read)[1])
