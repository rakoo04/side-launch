# side-launch

side-launch is a Claude Code skill for people with finished side projects that turns one into a small open-source launch: a checked repo, a short video and ready-to-post text.

![side-launch checks a project, then makes one repo, one video and one page of posts](preview.png)

## Try it

```bash
git clone https://github.com/rakoo04/side-launch ~/.claude/skills/side-launch
```

Open your project in Claude Code and say `open source this project with side-launch`.

You need Python 3.9 or newer. `gitleaks` makes the secret check stronger, `ffmpeg` is for video, and `gh` is for publishing and results.

## What it does

- **Decides** if the project should be public at all: go, change first, or keep private
- **Checks** for keys, home-folder paths, emails, your private words, licences and brand names
- **Writes** the name, description, topics and README in words people search for
- **Makes** one 15-20 second video from real footage, tall and wide
- **Drafts** posts for X, YouTube Shorts and Instagram, with an upload checklist
- **Logs** visitors, stars and followers on day 2 and day 14

## Does it publish anything by itself?

No. It prepares everything, lists each public step and waits for your yes.

## Will it get me stars?

Nobody can promise that. It removes the usual reasons a small project is ignored, then tells you what happened.

## Good to know

- Tested on two projects by its maker: a small Android app and this skill. A clean scan is not proof that a project is safe.
- The check runs on your computer. The script sends nothing.
- You can use the check alone: `python3 scripts/preflight.py path/to/project`

## Compared with

For a full launch campaign, use [oss-launch](https://github.com/samber/developer-relations-skills). For a deep release audit, use [open-sourcing](https://github.com/trailofbits/skills). Both, and [repo-launch-video](https://github.com/iart-ai/motion-skills), shaped the ideas here.

## Licence

MIT. Directed by [Rakoo Vibe](https://x.com/meghwal11), built mostly by Claude Code.

The article in the preview image is "Purr" from Wikipedia, CC BY-SA 4.0.
