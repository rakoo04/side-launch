#!/usr/bin/env python3
"""Check a project before it goes public, or make a clean copy of it.

  preflight.py PROJECT [--terms FILE] [--json]    report blockers and things to review
  preflight.py PROJECT --copy DEST                copy without history, keys, build output or junk

Exit code: 0 no blockers, 1 blockers found, 2 the check could not finish.
Secret values are never printed. Python 3.9+, no packages needed.
"""
import argparse, fnmatch, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "build", "dist", "target", ".gradle", ".idea",
             ".next", ".cache", ".pytest_cache", "DerivedData", "Pods"}
JUNK = [".DS_Store", "Thumbs.db", "*.pyc", "*.log", "*.idsig", "*.swp"]
KEYS = [".env", ".env.*", "*.keystore", "*.jks", "*.p12", "*.pfx", "*.pem", "*.key", "id_rsa*", "id_ed25519*",
        "*.mobileprovision", "google-services.json", "GoogleService-Info.plist", "credentials*.json",
        "service-account*.json", ".npmrc", ".pypirc", ".netrc", "settings.local.json"]
KEYS_OK = [".env.example", ".env.sample", ".env.template"]
MEDIA = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".mp4", ".mov", ".mp3", ".wav", ".m4a", ".ttf", ".otf", ".woff",
         ".woff2", ".pdf"}
BINARY = {".apk", ".aab", ".ipa", ".exe", ".dmg", ".zip", ".jar", ".so", ".dylib", ".dll"}
BRANDS = ["YouTube", "Netflix", "Prime Video", "Disney", "Hotstar", "Spotify", "WhatsApp", "Instagram", "TikTok",
          "Facebook", "Google", "Apple", "Amazon", "Microsoft", "OpenAI", "ChatGPT", "Claude", "Tesla"]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}")
EMAIL_OK = re.compile(r"@(example\.|users\.noreply\.github|.*\.example$|test\.|localhost)|noreply@|^git@", re.I)
HOME = re.compile(r"(?:/Users/|/home/|C:\\Users\\)([A-Za-z0-9._-]+)")
HOME_OK = {"you", "user", "username", "name", "me", "runner", "Shared", "example"}
SECRET = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{36,}\b|"
                    r"\bsk-[A-Za-z0-9_-]{20,}|\bAIza[0-9A-Za-z_-]{35}\b|\bxox[abprs]-[A-Za-z0-9-]{10,}")
NOTE = re.compile(r"\b(?:confidential|proprietary|internal use only|personal use only|all rights reserved|"
                  r"under nda|(?:do not|don't) (?:share|distribute|publish)|before (?:sharing|publishing))\b", re.I)
TERMS = Path(os.environ.get("SIDE_LAUNCH_HOME", "~/.config/side-launch")).expanduser() / "private-terms.txt"
BIG = 5 * 1024 * 1024


def match(name, patterns):
    return any(fnmatch.fnmatch(name, p) for p in patterns)


def is_key(name):
    return match(name, KEYS) and name not in KEYS_OK


def walk(root):
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for f in sorted(files):
            yield Path(folder) / f


def gitleaks(root, mode):
    """Findings as (file, rule), or None when gitleaks is missing. Raises when it fails."""
    if not shutil.which("gitleaks"):
        return None
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "r.json"
        run = subprocess.run(["gitleaks", mode, str(root), "--no-banner", "--redact", "--report-format", "json",
                              "--report-path", str(report)], capture_output=True, text=True, timeout=300)
        if run.returncode not in (0, 1) or not report.exists():
            raise RuntimeError("gitleaks %s failed: %s" % (mode, run.stderr.strip()[-300:]))
        rows = json.loads(report.read_text() or "[]") or []
    return sorted({(r.get("File", "?"), r.get("RuleID", "?")) for r in rows})


def check(root, terms):
    blockers, review, notes = [], [], []
    brands, media, emails_seen = {}, [], set()
    for path in walk(root):
        rel, name = str(path.relative_to(root)), path.name
        if path.is_symlink():
            review.append("link to another place: " + rel)
            continue
        if is_key(name):
            blockers.append("key or private settings file: " + rel)
            continue
        if match(name, JUNK):
            continue
        size = path.stat().st_size
        if size > BIG:
            review.append("large file (%.1f MB): %s" % (size / 1048576, rel))
        ext = path.suffix.lower()
        if ext in BINARY:
            review.append("app or archive, belongs in a release, not the repo: " + rel)
            continue
        if ext in MEDIA:
            media.append(rel)
            continue
        raw = path.read_bytes()
        if b"\0" in raw[:4096]:
            review.append("binary file, not readable by this check: " + rel)
            continue
        for n, line in enumerate(raw.decode("utf-8", "replace").splitlines(), 1):
            at = "%s:%d" % (rel, n)
            if SECRET.search(line):
                blockers.append("looks like a secret: " + at)
            for user in HOME.findall(line):
                if user not in HOME_OK:
                    blockers.append("home folder path: " + at)
            for mail in EMAIL.findall(line):
                if not EMAIL_OK.search(mail):
                    review.append("email address: " + at)
            if NOTE.search(line):
                review.append("note that may limit sharing: " + at)
            low = line.lower()
            for t in terms:
                if t.lower() in low:
                    blockers.append("one of your private terms: " + at)
            for b in BRANDS:
                if re.search(r"\b" + re.escape(b.lower()) + r"\b", low):
                    brands.setdefault(b, set()).add(rel)
    found = gitleaks(root, "dir")
    if found is None:
        review.append("gitleaks isn't installed, so only a few common key shapes were checked")
    else:
        for file, rule in found:
            rel = os.path.relpath(file, root) if os.path.isabs(file) else file
            if not set(Path(rel).parts) & SKIP_DIRS:
                blockers.append("secret found by gitleaks (%s): %s" % (rule, rel))
        notes.append("gitleaks checked the files")
    if (root / ".git").exists():
        old = gitleaks(root, "git")
        if old:
            blockers.append("%d secret(s) in the git history: publish a copy without history" % len(old))
        elif old is not None:
            notes.append("gitleaks checked the git history")
        log = subprocess.run(["git", "-C", str(root), "log", "--format=%ae"], capture_output=True, text=True)
        emails_seen = {e for e in log.stdout.split() if not EMAIL_OK.search(e)}
        if emails_seen:
            review.append("%d author email(s) in the git history" % len(emails_seen))
    if media:
        review.append("%d image, sound, font or PDF file(s), check rights and what they show: %s"
                      % (len(media), ", ".join(media[:8]) + (" ..." if len(media) > 8 else "")))
    if brands:
        review.append("brand names, check none suggests a link that isn't there: "
                      + "; ".join("%s (%s)" % (b, ", ".join(sorted(f)[:3]) + (" ..." if len(f) > 3 else ""))
                                  for b, f in sorted(brands.items())))
    names = {p.name.lower().split(".")[0] for p in root.iterdir()}
    if not names & {"license", "licence", "copying"}:
        review.append("no licence file yet")
    if "readme" not in names:
        review.append("no README yet")
    uniq = lambda rows: list(dict.fromkeys(rows))
    return {"blockers": uniq(blockers), "review": uniq(review), "notes": notes}


def copy(root, dest):
    if dest.exists() and any(dest.iterdir()):
        sys.exit("Stopped: %s already has files in it." % dest)
    if dest == root or root in dest.parents:
        sys.exit("Stopped: the copy must be outside the project folder.")
    kept, left = 0, []
    for path in walk(root):
        rel = path.relative_to(root)
        if path.is_symlink() or is_key(path.name) or match(path.name, JUNK) or path.suffix.lower() in BINARY:
            left.append(str(rel))
            continue
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest / rel)
        kept += 1
    print("Copied %d file(s) to %s" % (kept, dest))
    print("Left out: " + (", ".join(left) if left else "nothing") + ", plus history and build folders")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project")
    ap.add_argument("--copy", metavar="DEST")
    ap.add_argument("--terms", metavar="FILE", help="private words, one per line (default: ~/.config/side-launch/private-terms.txt)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    root = Path(a.project).expanduser().resolve()
    if not root.is_dir():
        print("Not a folder: %s" % root, file=sys.stderr)
        return 2
    if a.copy:
        copy(root, Path(a.copy).expanduser().resolve())
        return 0
    terms = []
    if a.terms or TERMS.is_file():
        f = Path(a.terms).expanduser() if a.terms else TERMS
        if not f.is_file():
            print("Private terms file not found: %s" % f, file=sys.stderr)
            return 2
        terms = [t.strip() for t in f.read_text().splitlines() if t.strip() and not t.startswith("#")]
    try:
        r = check(root, terms)
    except (RuntimeError, subprocess.TimeoutExpired, OSError, ValueError) as e:
        print("The check did not finish, so this is not a pass: %s" % e, file=sys.stderr)
        return 2
    if not terms:
        r["review"].append("no private words to look for: list yours in " + str(TERMS))
    if a.json:
        print(json.dumps(r, indent=1))
    else:
        for title, key in (("BLOCKERS", "blockers"), ("REVIEW BY HAND", "review"), ("DONE", "notes")):
            print("%s (%d)" % (title, len(r[key])))
            for row in r[key]:
                print("  - " + row)
        print("A clean result is not proof. Finish the list in references/safety.md.")
    return 1 if r["blockers"] else 0


if __name__ == "__main__":
    sys.exit(main())
