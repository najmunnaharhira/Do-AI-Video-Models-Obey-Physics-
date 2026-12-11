import unittest,tempfile,hashlib
from pathlib import Path
from study import inventory,counts
class Checks(unittest.TestCase):
    def test_inventory(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d,"clip.MOV").write_bytes(b"x")
            Path(d,"notes.txt").touch()
            self.assertEqual(list(inventory(d)),[["clip.MOV",1,hashlib.sha256(b"x").hexdigest()]])
    def test_counts(self):
        r=dict(cohort="pilot",attempt_id="a",model_version="fixture",task="M01",arm="plain",status="provider_failure")
        self.assertEqual(counts([r])[0][-2:],["provider_failure",1])
        with self.assertRaises(ValueError): counts([r,r])
        with self.assertRaises(ValueError): counts([dict(r,status="missing")])
