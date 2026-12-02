import contextlib
import importlib
import io
import json
import os
import subprocess
import sys
import unittest

os.environ["ZENOFSKILLS_QUIET"] = "1"

import zenofskills  # noqa: E402
from zenofskills import render  # noqa: E402
from zenofskills.__main__ import main  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = len(zenofskills.PRINCIPLES)


def run_cli(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        main(list(args))
    return buf.getvalue()


def run_py(args, quiet):
    env = dict(os.environ)
    env.pop("ZENOFSKILLS_QUIET", None)
    if quiet:
        env["ZENOFSKILLS_QUIET"] = "1"
    return subprocess.run(
        [sys.executable] + args, cwd=ROOT, env=env,
        capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout


class TestData(unittest.TestCase):
    def test_stable_numbers(self):
        self.assertEqual([p.number for p in zenofskills.PRINCIPLES], list(range(1, N + 1)))

    def test_every_principle_complete_and_themed(self):
        for p in zenofskills.PRINCIPLES:
            self.assertIn(p.theme, zenofskills.THEMES)
            for field in (p.text, p.explanation, p.do, p.dont):
                self.assertTrue(field.strip(), p.number)

    def test_every_theme_used(self):
        for theme in zenofskills.THEMES:
            self.assertTrue(zenofskills.by_theme(theme))

    def test_texts_are_unique(self):
        texts = [p.text for p in zenofskills.PRINCIPLES]
        self.assertEqual(len(texts), len(set(texts)))

    def test_lookup(self):
        self.assertEqual(zenofskills.get(1).number, 1)
        with self.assertRaises(KeyError):
            zenofskills.get(N + 1)
        with self.assertRaises(ValueError):
            zenofskills.by_theme("vibes")

    def test_version_matches_pyproject(self):
        with open(os.path.join(ROOT, "pyproject.toml"), encoding="utf-8") as f:
            self.assertIn('version = "%s"' % zenofskills.__version__, f.read())


class TestImportSideEffect(unittest.TestCase):
    def test_import_prints_like_import_this(self):
        self.assertIn("1. " + zenofskills.PRINCIPLES[0].text, run_py(["-c", "import zenofskills"], quiet=False))

    def test_quiet_env_silences_import(self):
        self.assertEqual(run_py(["-c", "import zenofskills"], quiet=True), "")

    def test_python_dash_m_prints_once(self):
        out = run_py(["-m", "zenofskills", "--themes"], quiet=False)
        self.assertIn("by theme", out)
        self.assertNotIn("\n1. " + zenofskills.PRINCIPLES[0].text, out)

    def test_verbose_module(self):
        mod = importlib.import_module("zenofskills.verbose")
        self.assertIn("Verbose Edition", mod.VERBOSE_ZEN)


class TestCLI(unittest.TestCase):
    def test_default_is_concise(self):
        self.assertEqual(run_cli().rstrip("\n"), render.concise().rstrip("\n"))

    def test_examples_include_do_and_dont(self):
        out = run_cli("--examples")
        self.assertEqual(out.count("Do:"), N)
        self.assertEqual(out.count("Don't:"), N)

    def test_checklist_is_markdown(self):
        self.assertEqual(run_cli("--checklist").count("- [ ]"), N)

    def test_json_round_trips(self):
        self.assertEqual(len(json.loads(run_cli("--json"))["principles"]), N)

    def test_single_principle(self):
        self.assertTrue(run_cli("-n", "1").startswith("1. "))

    def test_bad_number_exits(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            run_cli("-n", str(N + 50))


if __name__ == "__main__":
    unittest.main()
