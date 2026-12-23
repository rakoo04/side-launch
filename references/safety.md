# Safety check

Publishing can't be undone: forks, caches and archives keep copies. When unsure, choose CHANGE FIRST.

## The scan covers part of this
`preflight.py` looks for secrets, key files, home-folder paths, email addresses, your own private terms, large files, media files and brand names. A clean scan is not proof. Read the results and check the rest by hand:

1. **Secrets.** A key that was ever in the code is burned: replace it at the provider, then publish a copy without history. Rewriting history misses forks and caches.
2. **People.** Real names, faces, voices, messages, customer data, addresses, car plates, screenshots of accounts. Check images and video frames, not only text.
3. **Ownership.** Was it built at a job, for a client, or from someone's course or template? If so, get permission first.
4. **Licences.** List every copied file, library, font, icon, sound and image. Forked or copied GPL code means the release must be GPL too. No licence on a source means no permission.
5. **Names and logos.** A brand in the project's name, icon or main image suggests a link that isn't there. Use a plain name. "Works with X" in the text is usually fine if true; copied logos are not.
6. **Other people's terms.** Does it log in as the user, change someone's pages, scrape, skip ads, get past DRM or a limit, or claim a category it isn't in? Open the current terms and link the clause. If that is the main purpose: KEEP PRIVATE.
7. **Harm.** What happens if a stranger uses it badly: in a car, on a body, with money, on someone else's data? If the project relies on another system to keep people safe, say so and test it.
8. **Install trust.** An app file needs its own signing key, kept out of the repo. Never ship a debug key. Publish a SHA-256 for each download.

You are not a lawyer. Say "my reading" for terms and licences.

## A project is a good fit when
- someone other than the maker has the problem;
- a stranger can try it in a few minutes, without the maker's accounts or hardware;
- it does one thing that can be shown on video;
- the maker is happy for it to be public with no support promised.
