# Setting this up

Four steps. The only fiddly one is the token.

## 1. Make the repository

This project can stay in a repository named `readme`. GitHub only displays a
profile README from a separate public repository named exactly after your
account (`p-mateusz`). To show this card on your profile, create that profile
repository and put a README there that embeds the SVGs generated here.

```bash
cd ~/Downloads/p-mateusz
git init -b main
git add -A
git commit -m "Profile card"
gh repo create p-mateusz --public --source=. --push
```

## 2. Make a token

The card counts private repositories, and the Action needs permission to ask
about them. A default `GITHUB_TOKEN` cannot see across repositories, so it has
to be a personal access token.

1. Create a personal access token. A classic token needs the **`repo`** and
   **`read:user`** scopes.
2. If you use a fine-grained token, set **Repository access** to **All
   repositories** (not only `readme`) and grant read access to repository
   metadata and contents. A token limited to this repository makes the card
   report only one repository.
3. Give it a long expiry, or you will be back here in 30 days.
4. Copy the token.

Add it as an environment secret named `ACCESS_TOKEN` in the environment
`ACCESS_TOKEN`:

```bash
gh secret set ACCESS_TOKEN --repo p-mateusz/readme --env ACCESS_TOKEN
# paste the token when prompted
```

## 3. Run it once

```bash
gh workflow run "Rebuild profile card" --repo p-mateusz/readme
gh run watch --repo p-mateusz/readme
```

After that it rebuilds itself at 04:00 UTC every day.

## 4. Check your profile

<https://github.com/p-mateusz>

---

# Changing things

## The words

Everything static lives in the `STATIC` list at the top of `today.py`. Add a
line, delete a line, rename a section - it is a plain list and the layout
measures itself afterwards.

```bash
python3 today.py --offline     # redraw from cached stats, no network
open dark_mode.svg             # look at it
```

## The colors

The dark and light palettes are in `THEMES` near the top of `today.py`. Edit
the hex colors there, then redraw the cards with `python3 today.py --offline`.

## The portrait

```bash
python3 make_ascii.py --preview                          # try settings
python3 make_ascii.py --box 120,50,240,260 --gamma 0.6   # tune the crop
python3 make_ascii.py                                    # save it
python3 today.py --offline                               # redraw the cards
```

The single biggest improvement is a better source photo. Drop a tight,
high-contrast head-and-shoulders crop in as `photo.png` and re-run. A wide
shot with a bright background behind a dark subject - which is what the
current avatar is - is the hardest case there is. The card automatically
fits the portrait's height to the text panel.

If the photo is a JPEG, convert it first:

```bash
sips -s format png yourphoto.jpg --out photo.png
```

## The line count

`Lines of code` is the least trustworthy number on the card. A single
committed lockfile or vendored dependency adds six figures without a line
being written by hand. Three knobs at the top of `today.py`:

- `SHOW_LINES_OF_CODE = False` removes the line entirely.
- `MAX_LINES_PER_COMMIT` (default 1000) drops repositories whose commits
  average more than that many changed lines. Each run prints what it skipped.
- `EXCLUDE_REPOS` drops named repositories by hand.
