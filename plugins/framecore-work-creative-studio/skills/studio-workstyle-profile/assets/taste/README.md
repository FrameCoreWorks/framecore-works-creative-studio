# Taste memory

One small file, `taste.json`, in the user's own home folder: what they chose, what they rejected and why, rules they stated and ideas already made. The next ideas start closer to this person and never offer the same thing twice. The rules for reading people fairly are in [taste from explicit choices](../../references/taste-learning.md); this page is the tool.

## When

1. **Before ideas** (directions, a look, a hook, music): `python3 taste.py card --medium film` (`motion`, `graphic`, `text`, `sound`), with `--brand "Name"` when the work is for a brand. For standalone slogans or headlines, [Copy Voice](../../../copy-voice/SKILL.md) checks the card after private drafts and before choosing. Known rules apply throughout. No code in this host: use the notes the user keeps in the Project or in the host's memory. Skip it for an exact edit or a finished concept.
2. **After a real choice or rejection**, add it at once, in the same turn, in a few neutral words, with the user's own reason:

```sh
python3 taste.py add liked "the town lights up by itself" --why "ends on people" --medium film --project harbour
python3 taste.py add rejected "neon city at night" --why "seen it everywhere" --tag neon --project harbour
python3 taste.py add rule "no zoom-out in the middle of a shot" --about movement --medium film
python3 taste.py add used "a repair ticket becomes the timeline" --brand "Example Watches"
```

3. **When finished work amazes them** ("this is it", "I want this level"), theirs or somebody else's, or disappoints them as too simple, set **the bar**:

```sh
python3 taste.py add liked "a city grows inside a phone" --bar --about work --medium film --why "a story with a reason" \
  --seen "one unbroken camera move, light with a cause" --picture sheet.png
python3 taste.py add rejected "six styles shown one after another" --bar --about work --medium film --why "very simple animations"
```

   `--why` holds their words only; `--seen` is your own reading of what carries the piece, so look at it first; `--picture` keeps a copy of a still in `bar/` beside the notes. A user who wants a higher level but has no example yet gets one question: which film or poster do you wish you had made?
4. **When the card says the user was not asked**, finish the useful work first. After their first real choice, end the reply with one line: may I remember what you choose and reject? It stays in one file on this computer, nothing is sent, and "taste off" stops it. Then run `on --user-said "..."` or `off`. Never ask twice, never save first and tell later. An explicit "remember that I like..." is already a yes.

## The bar

The card opens with it when it exists. For text read the lines aloud and compare them privately against the user’s reasons. Keep taste notes out of the copy. For pictures and film hold every direction beside it **before showing**: is there an event as strong, and a reason for it, in this subject? Say it in one line per direction ("beside your bar: ..."); rework or drop what has none. Look at the pictures it names, then at your trial frames or your finished frames: the weaker one tells you what to repair. Take the level and never the subject, plot or look; two films that resemble the bar are two copies. The bar does not decide the size of the job: a quick sketch stays a sketch.

## How to use the card

- Order: the user's words now, the [project passport](../../../pipeline-core/assets/passport/README.md), the [brand's DNA](../../../marketing/references/brand-dna.md), then taste. A brand may be loud although its designer likes quiet.
- It removes and tilts; it does not write the ideas. Skip what was rejected for a reason that still holds and everything under "already made". Let a liked trait shape one direction. Keep at least one direction the card would not predict, and say so in three words ("outside your usual"): a memory that only repeats makes every project look the same.
- One rejection without a reason covers that one proposal. A trait counts as a pattern only after two separate projects. When the card shows a contradiction, ask only if it decides something.
- Say in a few words what you used ("no neon, as you asked last time"), so the user can correct it. "What do you know about my taste?" is answered with `list`. A correction is `remove t3` and a new note.

Use the full brand name with `--brand`. Case and spacing may vary. Keep punctuation, since a kit folder name can lose it.

## Kept private

- The file is created only after a yes, is readable by its owner only, and holds no contacts, prices, files or conversations; the tool refuses e-mail addresses, phone numbers and long texts, and refuses to write inside a plugin.
- A note with `--brand` shows only for that brand. In short lists the brand’s own examples take priority, then the most recent general ones. Stated rules always appear. In shared text (a brief, a client file, a handoff) taste is left out unless the user asks.
- Each `--bar --picture` keeps a separate local copy in `bar/` beside the selected profile. Only attach a still the user wants to keep. The original stays where it is.
- `remove t3` deletes a verified copy after its last note goes away. Use `forget --yes` only when the user asks to delete that profile and its verified copies. If a warning appears, tell the user that pictures may remain. Old copies such as `bar/t1.png`, moved or changed files and links need manual review. Never clear the directory.
- `export` and `import` transfer notes without picture names or local ownership records. Use `export out.json --without-brands` to omit client notes. Nothing synchronizes by itself.
- A cloud or chat computer is deleted after the session. There, keep the file in a private folder the user names (`--file` or `FRAMECORE_TASTE`), or give them the export to add to their Project. Never in a public repository.

## For maintainers

`taste.py` is owned here (`framecore-taste/1`) and may be copied byte for byte into a companion, which then reads the same file. Add optional fields freely, never rename or reuse one. Python's standard library only, no network. Tests: `tests/taste_test.py`.
