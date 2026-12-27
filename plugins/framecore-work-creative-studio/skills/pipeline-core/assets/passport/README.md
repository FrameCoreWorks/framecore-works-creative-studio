# Project passport

One small file, `framecore-passport.json`, in the project's folder. Creative Studio, FrameMotion, FrameCut, Open Assets and Toolbox read it, so the user explains the project once, and a film made in several tools keeps one idea, one palette and one set of words. It is the file form of the creative part of Project State, not a second one ([example](example.json)).

## When

- **Read it first.** At the start of any creative task look for the file here and up to four folders above (`python3 passport.py show`). If `show` reports an inherited file, verify that the parent folder belongs to this project before using any values. For a different project ignore that file, start in the new project's own folder with `python3 passport.py --file framecore-passport.json init --title "New title"` when appropriate, and pass its explicit path. Reuse confirmed answers. No file means nothing changes.
- **Start one** when the work goes on after the first answer: a direction is chosen, several pieces belong together, or another plugin takes over. Not for one prompt, one correction or a question. Say it in one line: "I am keeping the decisions in `framecore-passport.json` in this project's folder." When the user does not want the file, do not write it.
- **Remember what was offered.** In an ongoing project run `python3 passport.py shown "first action and result" "second action and result"` with one short description per new direction actually shown, including unchosen ones. Read `python3 passport.py show` before offering more. Compare meaning yourself. The command skips exact retries and appends to the current list, so you never have to copy earlier rounds. Keep the list out of taste memory. Save one round at a time.
- **Hand it on.** Check the project title and folder before reusing a parent's file. Give the companion the path and revision. For delegated work one lead writes, others return proposed changes. Without files pass only the relevant agreed values inline.
- **On return** run `python3 passport.py --file PATH show`. Apply only the changes still needed, e.g. `python3 passport.py --file PATH --expect-revision 7 set sound.direction dry` for revision 7. Use the new revision for each subsequent `set`, `add` or `decide`. If busy or stale, reread and reconcile before retrying. Never replay an old list over newer work.

## Change one line

Read the current copy first. For a wording correction prefer `python3 passport.py set copy.end.text "Until tomorrow" --user-said "Change the closing title to Until tomorrow"` with the actual ID, new text and user request. Here `end` identifies one row by ID, never by position. The value stays literal text, including numbers and quotes. Missing or ambiguous IDs stop the edit. Other rows, timing and locks stay intact.

## What goes in

Every part is optional; write what is known, leave out what is not. Unknown extra fields are kept.

| Part | Holds | Usually written by |
| --- | --- | --- |
| `project` | `title`, `language` of the audience, `shown_ideas` (short descriptions of directions already offered) | whoever starts it |
| `brief` | `goal`, `audience`, `deliverables` (`id`, `format`, `seconds`), `brand_kit` (a path) | Studio |
| `subject` | `name`, `portrait` (each `line` with its `source`), `already_used` | whoever [researched it](../../../research-evidence/references/subject-research.md) |
| `idea` | `sentence` (what we see and what changes), `why`, `set_aside` | the owner of the concept |
| `look` | `colors` (`ground`, `ink`, `accent`, optional `second`, as `#rrggbb`), `fonts` (`display`, `text`: `family`, `weight`, `file`), `movement`, `light`, `texture` (`grain` 0 to 1), `repeats`, `never` | the first plugin that designs a picture |
| `sound` | `direction`, `leaves_free`, `music` (a path) | audio, FrameMotion or FrameCut |
| `copy` | exact visible or spoken words: `id`, `text`, `locked` | the copy owner |
| `assets` | `path` relative to the passport, `role`, `source`, `licence` | whoever brought the file |
| `decisions` | what was chosen, by whom, why | everyone, by appending |
| `locked` | fields only the user changes, such as `idea` or `look.colors` | from the user's decisions |

Keep it to one screen: decisions, not discussion. No prices, contacts, passwords, private notes about people or whole transcripts. It stays in the project's folder and is not published with the work.

## Rules

1. **The user's newest words win** over the file. Update the file, then work.
2. **Only the user locks.** Record a choice in the user's words: `python3 passport.py decide "Direction 2 with the ending of 3" --about idea --reason "..." --lock idea`. A locked field changes only with `--user-said "..."`, which leaves a trace. Never invent that sentence. When replacing `copy`, keep each locked line intact or quote the requested change with `--user-said`. Give new lines distinct IDs. This command replaces the whole list. Approval does not check which words changed. Compare against the current revision and preserve every other row, ID and lock.
3. **Propose, do not overwrite.** A plugin that needs another colour or word says so and asks; a detail inside its own craft it settles alone (`--by framemotion`).
4. **Use the values.** `python3 passport.py look` prints the colours the way FrameMotion's film plan and `--look` take them; FrameCut puts the same `look` into its look card. In footage the frame decides first, and the colours picked from it go into the passport.
5. **Compare before delivery.** `python3 passport.py compare plan.json page.html` lists colours outside the palette and locked words that are missing. A tint may be right; a second red usually is not. It reads text files, not pixels: the finished frames are still looked at.

`python3 passport.py check` tests the structure, the contrast of ink on ground and the files named. Python's standard library only, no network.

Writes check the revision under an exclusive staging file (`.framecore-passport.json.writing`). If a writer crashes, confirm it has stopped and inspect both files before moving the staging file aside. Manual changes without a revision increase and older tools can bypass this protection.

## For maintainers

`passport.py` is owned here and copied byte for byte into FrameMotion and FrameCut, so each works alone. Change it here first. The names of the fields are the contract `framecore-passport/1`: add optional fields freely, never rename or reuse one.
