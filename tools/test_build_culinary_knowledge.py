"""Validación del transporte CRK independiente de la vista experimental."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from build_culinary_knowledge import build_knowledge


class KnowledgeTransportTests(unittest.TestCase):
    def setUp(self):
        self.projection = b"projection"
        self.index = b"index"
        self.explorer = {"source_commit":"a"*40,"index_sha256":hashlib.sha256(self.index).hexdigest(),
                         "recipes":[{"id":"REC-1","source_path":"01_Arroces/test.md"}]}
        self.view = {"projection_sha256":hashlib.sha256(self.projection).hexdigest(),
                     "nodes":{"REC-1":{"id":"REC-1","tipo":"receta","path":"01_Arroces/test.md"},
                              "TEC-1":{"id":"TEC-1","tipo":"tecnica","path":"00_Bases/03_Tecnicas/técnica.md"}},
                     "diagnostics":[{"internal":True}]}

    def render(self, path):
        from copy import deepcopy
        with patch("build_culinary_knowledge.build", return_value=deepcopy(self.view)):
            return build_knowledge(path,path,self.projection,self.index,self.explorer)

    def test_transport(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            for n in self.view["nodes"].values():
                path=root/n["path"];path.parent.mkdir(parents=True,exist_ok=True);path.write_text("test")
            raw=self.render(root);self.assertEqual(raw,self.render(root))
            data=json.loads(raw)
            self.assertNotIn("diagnostics",data)
            self.assertEqual(data["nodes"]["TEC-1"]["href"],"00_Bases/03_Tecnicas/t%C3%A9cnica.html")
            self.assertEqual(data["index_sha256"],self.explorer["index_sha256"])

    def test_mismatch_and_absent(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            with self.assertRaisesRegex(ValueError,"Fuente no publicada"):
                self.render(root)
            self.view["projection_sha256"]="0"*64
            with self.assertRaisesRegex(ValueError,"Proyección CRK incompatible"):
                self.render(root)

    def test_traversal(self):
        self.view["nodes"]["TEC-1"]["path"]="../bad.md"
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            path=root/"01_Arroces/test.md";path.parent.mkdir();path.write_text("test")
            with self.assertRaisesRegex(ValueError,"Ruta inválida"):
                self.render(root)
