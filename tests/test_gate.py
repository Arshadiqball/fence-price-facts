import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "fence-price-facts" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "fence-price-facts" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_fence_price_facts", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'quotes': ['Cedar fence 2800', 'Pine fence 1900'], 'chosen': 'Vinyl fence 6000'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("choices" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
