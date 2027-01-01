import importlib.util
import pathlib
import tempfile
import unittest
spec = importlib.util.spec_from_file_location("validator", pathlib.Path(__file__).resolve().parents[1] / "scripts/validate_suite.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class ValidationTests(unittest.TestCase):
    def test_current_suite(self):
        errors, count = validator.validate(validator.ROOT)
        self.assertEqual(errors, [])
        self.assertEqual(count, 20)

    def test_missing_suite(self):
        with tempfile.TemporaryDirectory() as tmp:
            errors, count = validator.validate(pathlib.Path(tmp))
            self.assertTrue(errors)
            self.assertEqual(count, 0)
