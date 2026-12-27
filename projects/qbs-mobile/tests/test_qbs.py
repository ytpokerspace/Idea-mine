import tempfile, unittest
from pathlib import Path
import qbs
class QbsTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name); qbs.init(self.root)
 def tearDown(self): self.tmp.cleanup()
 def test_manifest_round_trip(self):
  p=self.root/'data'/'personas'/'sample.yaml'; p.write_text('name: systems engineer\n',encoding='utf-8'); qbs.build(self.root); self.assertEqual(qbs.verify(self.root),0)
 def test_manifest_detects_change(self):
  p=self.root/'data'/'personas'/'sample.yaml'; p.write_text('name: alpha\n',encoding='utf-8'); qbs.build(self.root); p.write_text('name: beta\n',encoding='utf-8'); self.assertEqual(qbs.verify(self.root),1)
 def test_stop_blocks_manifest(self):
  qbs.stop(self.root,True)
  with self.assertRaises(RuntimeError): qbs.build(self.root)
 def test_credentials_excluded(self):
  p=self.root/'data'/'inbox'/'credentials.json'; p.write_text('{"token":"fixture"}',encoding='utf-8'); self.assertEqual(qbs.files(self.root),[])
if __name__=='__main__': unittest.main()
