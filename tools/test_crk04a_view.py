"""Controles unitarios de la vista experimental CRK."""
import unittest
from hashlib import sha256
from experiment_crk04a_view import catalog_html, detail_html
from experiment_crk03 import build


class ViewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = build(ref="ad9295bbfed7e263ada2d7a3b64c57ccbbf16e69")

    def test_catalog(self):
        html = catalog_html(self.view)
        self.assertEqual(html.count('<li data-kind='),675)
        self.assertIn('REC-0023.html',html)
        self.assertIn('REC-0071.html',html)

    def test_wrong_source(self):
        with self.assertRaisesRegex(ValueError,"Fuente incompatible"):
            detail_html(self.view,"PLA-0213",b"modified")

    def test_escape_and_direction(self):
        from copy import deepcopy
        v=deepcopy(self.view)
        raw=b"<script>alert(1)</script>"
        v["nodes"]["PLA-0213"]["sha256"]=sha256(raw).hexdigest()
        html=detail_html(v,"PLA-0213",raw)
        self.assertIn("Sin referencias en esta dirección",html)
        self.assertIn("REC-0158.html",html)
        self.assertIn("&lt;script&gt;",html)
        self.assertNotIn("<script>alert(1)",html)
