# The drawer film, as code

The clay film on the front page. Every character, set, move and note of music is in these files, so you can ask Claude to change the story and render your own.

**You need:** [Blender](https://www.blender.org) 5, `ffmpeg`, and Python with `pillow`, `numpy`, `scipy` and `playwright`. The caption font path in `post.py` is for a Mac.

1. `python3 tex/make.py` makes the note and the two post cards. The text is in `tex/posts.json`.
2. Save a square picture of your project's page as `tex/page.png`.
3. Optional: put 24 pictures from your video in `tex/seq/` as `001.png` to `024.png`. They play on the little cinema screen.
4. `python3 sound.py` writes the music to `mix.wav`.
5. `blender -b --factory-startup -P drawer.py -- tall frames 0-246 24 100` draws the frames. Use `wide` for the landscape version.
6. `python3 post.py tall frames film.mp4` adds the captions and sound.

Try step 5 with `0-246 6 30` first. It is a rough, fast version for checking the movement.

| File | What to change there |
|---|---|
| `shots.py` | The story: who does what on which frame, the camera and the light |
| `drawer.py` | How a clay character is built and posed |
| `post.py` | The captions and the end labels |
| `sound.py` | The tune and the sounds |

The original also used three CC0 sounds from Freesound. Without them the film still has its music. To add them, save the files in `sounds/` under the names used in `sound.py`: [Swipe Whoosh](https://freesound.org/people/qubodup/sounds/60007) by qubodup, [Pop 01](https://freesound.org/people/MATRIXXX_/sounds/506546) by MATRIXXX_ and [Pop 2](https://freesound.org/people/greenvwbeetle/sounds/244654) by greenvwbeetle.
