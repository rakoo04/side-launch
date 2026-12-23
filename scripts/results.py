#!/usr/bin/env python3
"""Log how a launch is doing. Needs the GitHub CLI (gh), signed in as the repo's owner.

  results.py log OWNER/REPO [--note TEXT]    add today's numbers
  results.py show                            print the log

GitHub keeps traffic for 14 days only, so log on day 2 and day 14.
"""
import argparse, csv, json, os, subprocess, sys
from datetime import date
from pathlib import Path

LOG = Path(os.environ.get("SIDE_LAUNCH_HOME", "~/.config/side-launch")).expanduser() / "launches.csv"
COLS = ["date", "repo", "stars", "forks", "followers", "visitors_14d", "views_14d", "cloners_14d", "top_sources", "note"]


def api(path):
    run = subprocess.run(["gh", "api", path], capture_output=True, text=True, timeout=30)
    if run.returncode:
        sys.exit("GitHub said no to %s: %s" % (path, run.stderr.strip()[:200]))
    return json.loads(run.stdout)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["log", "show"])
    ap.add_argument("repo", nargs="?")
    ap.add_argument("--note", default="")
    a = ap.parse_args()
    if a.action == "show":
        print(LOG.read_text() if LOG.exists() else "Nothing logged yet.")
        return
    if not a.repo or a.repo.count("/") != 1:
        sys.exit("Give the repo as OWNER/REPO.")
    r = api("repos/" + a.repo)
    views, clones = api("repos/%s/traffic/views" % a.repo), api("repos/%s/traffic/clones" % a.repo)
    sources = api("repos/%s/traffic/popular/referrers" % a.repo)
    row = [date.today().isoformat(), r["full_name"], r["stargazers_count"], r["forks_count"],
           api("users/" + r["owner"]["login"])["followers"], views["uniques"], views["count"], clones["uniques"],
           "; ".join("%s %d" % (s["referrer"], s["uniques"]) for s in sources[:5]), a.note]
    LOG.parent.mkdir(parents=True, exist_ok=True)
    new = not LOG.exists()
    with LOG.open("a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(COLS)
        w.writerow(row)
    for k, v in zip(COLS, row):
        print("%-13s %s" % (k, v))
    print("Cloners are often bots, so don't count them as people.")


if __name__ == "__main__":
    main()
