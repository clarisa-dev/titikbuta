"""Tes gate.py — jalankan: python3 -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
GATE = os.path.join(HERE, "..", "gate.py")
FIX = os.path.join(HERE, "fixtures")


def run(fixture, stage="preflight"):
    p = subprocess.run(
        [sys.executable, GATE, "check", "--video", os.path.join(FIX, fixture), "--stage", stage],
        capture_output=True, text=True)
    return p.returncode, json.loads(p.stdout)


def status_of(out, rule):
    for r in out["results"]:
        if r["rule"] == rule:
            return r["status"]
    return None


class TestGate(unittest.TestCase):
    def test_pass_long(self):
        code, out = run("pass-long.json")
        self.assertEqual(code, 0)
        self.assertEqual(out["blocks"], 0)

    def test_src001_block(self):
        code, out = run("fail-src001.json")
        self.assertEqual(code, 1)
        self.assertEqual(status_of(out, "SRC-001"), "block")

    def test_tes_payoff_cut_block(self):
        code, out = run("tes-payoff-cut.json")
        self.assertEqual(code, 1)
        self.assertEqual(status_of(out, "SHT-001"), "block")

    def test_cliffhanger_no_link_block(self):
        code, out = run("cliffhanger-nolink.json")
        self.assertEqual(code, 1)
        self.assertEqual(status_of(out, "SHT-002"), "block")

    def test_cliffhanger_ok(self):
        code, out = run("cliffhanger-ok.json")
        self.assertEqual(code, 0)

    def test_flags_null_block(self):
        code, out = run("flags-null.json")
        self.assertEqual(code, 1)
        self.assertEqual(status_of(out, "PUB-003"), "block")

    def test_eval_599_fail(self):
        code, out = run("eval-fail-599.json", stage="evaluate")
        self.assertEqual(out["verdict"], "fail")

    def test_eval_low_views_inconclusive(self):
        code, out = run("eval-inconclusive.json", stage="evaluate")
        self.assertEqual(out["verdict"], "inconclusive")

    def test_eval_pass(self):
        code, out = run("eval-pass.json", stage="evaluate")
        self.assertEqual(out["verdict"], "pass")

    def test_bad_input_exit3(self):
        p = subprocess.run([sys.executable, GATE, "check", "--video", "/tidak/ada.json",
                            "--stage", "preflight"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 3)
        self.assertIn("error", json.loads(p.stdout))


if __name__ == "__main__":
    unittest.main()
