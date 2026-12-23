# Repo

GitHub search reads the **name, description and topics** by default, not the README. Google and AI assistants read the README. So the words people would type go in all four, once each, in plain sentences.

**Find the words first.** Write the sentence a stranger would type to find this ("android auto web browser", "scan git repo for secrets"). Check it in GitHub search and note who shows up.

| Part | Rule |
|---|---|
| Name | Lowercase, hyphens, 1-3 words, says what it does or is easy to recall. The owner must not have a repo with that name; if a known project does, pick another. Not a brand |
| Description | Under 120 characters: what the reader ends up with, then what it is. No "blazing", "ultimate", emoji |
| Topics | 5-10 real topics people browse. No brand you aren't connected to unless it's the platform it runs on |
| Homepage | The follow link or a demo, if there is one |
| Licence | MIT by default. GPL-3.0 if it contains GPL code. CC BY 4.0 for text or a course |

## README, in this order, under about 300 words

1. **Name**, then the result in one sentence: the reader's problem and what they end up with. Name the category (app, skill, extension) in the same paragraph so search finds it. Checks and features come later.
2. **The clip** as a GIF under 5 MB, or a screenshot of the real thing. If the project makes something, link one real example of it.
3. **Try it**: the shortest steps that work from a fresh copy, in a code block.
4. **What it does**: 3-5 short lines, each something a person can do.
5. **Good to know**: limits, what wasn't tested, safety, what it sends or stores.
6. **Compared with**: the closest alternative and when that's the better choice.
7. **Licence**, then one line: who made it and the follow link.

If an AI built part of the project itself, say so in one line. Help with the release doesn't count. Answer the two or three questions people would ask an assistant ("Does it need root?") as short headings with the answer first.

`preview.png` is 1280x640: the best frame of the video plus the name, readable at thumbnail size. No video yet? Use a real screenshot. Keep it in `<out>/launch/`, and copy it into the repo only if the README shows it. GitHub has no API for it, so uploading it in the repo's Settings is a job for the maker.
