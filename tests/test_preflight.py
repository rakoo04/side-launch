"""Run: python3 -m unittest discover tests"""
import subprocess, sys, tempfile, unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parent.parent / "scripts" / "preflight.py"
# Built in pieces so this file doesn't trip secret scanners.
FAKE_KEY = "ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8"


def run(*args):
    return subprocess.run([sys.executable, str(TOOL), *map(str, args)], capture_output=True, text=True)


class Preflight(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve() / "app"
        self.root.mkdir()
        (self.root / "README.md").write_text("# App\nWrite to hi@example.com\n")
        (self.root / "LICENSE").write_text("MIT\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_clean_project_passes(self):
        r = run(self.root)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_secret_blocks_and_is_not_printed(self):
        (self.root / "a.py").write_text("token = '%s'\n" % FAKE_KEY)
        r = run(self.root)
        self.assertEqual(r.returncode, 1)
        self.assertNotIn(FAKE_KEY, r.stdout + r.stderr)

    def test_home_path_key_file_and_private_term_block(self):
        (self.root / "b.sh").write_text("cd /Users/" + "somebody/app\n# for Acme Corp\n")
        (self.root / "debug.keystore").write_bytes(b"x")
        terms = Path(self.tmp.name) / "terms.txt"
        terms.write_text("acme corp\n")
        out = run(self.root, "--terms", terms).stdout
        for text in ("home folder path: b.sh:1", "private settings file: debug.keystore", "private terms: b.sh:2"):
            self.assertIn(text, out)

    def test_sharing_note_is_flagged(self):
        (self.root / "notes.txt").write_text("made for a client, ask them before sharing\n")
        self.assertIn("may limit sharing: notes.txt:1", run(self.root).stdout)

    def test_missing_terms_file_is_not_a_pass(self):
        self.assertEqual(run(self.root, "--terms", "/nope.txt").returncode, 2)

    def test_copy_leaves_keys_and_builds_behind(self):
        (self.root / "debug.keystore").write_bytes(b"x")
        (self.root / "build").mkdir()
        (self.root / "build" / "out.txt").write_text("x")
        dest = Path(self.tmp.name) / "copy"
        self.assertEqual(run(self.root, "--copy", dest).returncode, 0)
        self.assertEqual(sorted(p.name for p in dest.iterdir()), ["LICENSE", "README.md"])
        self.assertNotEqual(run(self.root, "--copy", dest).returncode, 0)


if __name__ == "__main__":
    unittest.main()
