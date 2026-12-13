# Publishing: what stays out of this public repo

The repo is public: Josh's portfolio, and a plugin others can install [D-069]. Run this check before every commit that will be pushed.

## Never tracked (`.gitignore` covers these)

- `library/`: Josh's books (PDFs and their text). **Never write their file names into a tracked file;** cite each book by its title.
- `private/`: correspondence, contacts, email drafts;
- `plugins/fusion-luthier/research/downloads/`: downloaded files;
- `projects/_scratch/`: test projects, such as the Telecaster accuracy test;
- third-party photos and overlays on them, under `projects/*/design/references/`.

## Check before pushing

Run `scripts/privacy-check.sh` after staging and before committing. A non-zero exit means stop. It blocks private paths, and every term in `private/privacy-patterns.txt` (never tracked): the shop's and contacts' names, Josh's town, his other projects, and the source names in the books' file names. Add a pattern whenever something new must stay out. The manual checks below cover what the script can't see.


1. `git status` and `git diff --cached --stat`: nothing from the list above is staged.
   Done when: none of those paths appear.
2. Grep the staged files for names and personal details: the shop's and its owner's real names, email addresses, phone numbers, street addresses, employer names, and anything from Josh's other projects (check names and terms from them too). Use "the shop" for the shop, and put contacts in `private/`.
   Done when: the grep returns nothing.
3. Images: only our own renders, drawings and charts are committed. Other people's photos stay local.
   Done when: every new image is ours.
4. Absolute home paths: write `~/…` instead of `/Users/<name>/…`.
   Done when: no `/Users/` paths are staged.
