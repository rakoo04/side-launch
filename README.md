# side-launch

**Your finished app is still in the drawer. Let's get it out.** Point Claude Code at it and get the launch made: a page that explains it, a short video and posts you can paste.

![The side-launch film: a small clay app waits in a dusty drawer with its suitcase packed, then gets its page, video and posts and climbs out](launch.gif)

Claude used this skill for its own launch: the film above, this page and [these posts](example/posts.md).

## Try it

```bash
git clone https://github.com/rakoo04/side-launch ~/.claude/skills/side-launch
```

Open your finished project in Claude Code and say:

> open source this project with side-launch

## What you get

| You get | What it is |
|---|---|
| **A page people understand** | A clean copy of your project with a name, a description and a README that say what it does |
| **A short video** | 15-20 seconds of your project really working, in tall and wide. Want a clay film like the one above? Its [source is here](example/drawer-film) to build on, and needs Blender |
| **Posts you can paste** | For X, YouTube Shorts and Instagram, with an upload checklist |
| **A safety check first** | Looks for leaked keys, private paths, emails and other people's brands. It tells you if the project should stay private |

Use it for a small app, a script that saves you time, a browser extension, or a Claude skill you made for yourself.

## Does it post anything by itself?

No. It prepares everything, shows you the list and waits for your yes.

## Will it get me users?

Nobody can promise that. It gets a finished project out of its folder and ready to show people. On day 2 and day 14 it shows you who came and from where.

## Good to know

- You need Claude Code and Python 3.9 or newer. `ffmpeg` is for the video, and `gh` is for publishing. `gitleaks` makes the safety check stronger.
- So far it has been tried on two projects: a small Android app and this skill. A clean check is not proof that a project is safe.
- You can run only the check, on your own computer: `python3 scripts/preflight.py path/to/project`

For a full launch campaign, use [oss-launch](https://github.com/samber/developer-relations-skills). For a deep release audit, use [open-sourcing](https://github.com/trailofbits/skills). Both, and [repo-launch-video](https://github.com/iart-ai/motion-skills), shaped the ideas here.

MIT licence. Directed by [Rakoo Vibe](https://x.com/meghwal11), built mostly by Claude Code.
