"""Tests of the reconstructed example using synthetic inputs."""
import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("example", Path(__file__).resolve().parents[1] / "examples/reconstructed/example.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class ExampleTests(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.select_port([-2, 4, 1]), 1)
        self.assertEqual(m.select_port([3, 3]), 0)
        with self.assertRaises(ValueError): m.select_port([])
        with self.assertRaises(ValueError): m.select_port([float("nan")])
if __name__ == "__main__":
    unittest.main()
