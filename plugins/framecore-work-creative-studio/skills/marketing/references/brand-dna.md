# Brand DNA

The passport of a brand: who it is, how it is recognised with the logo covered, how it looks, moves, sounds and speaks, what it never does, and which ideas it has already used. A kit without it gives the right colours on an idea any competitor could sign. It is the optional `dna` part of the same [brand kit](../../pipeline-core/references/brand-kit.md), so the compositor, the brand guide and the catalog of revisions keep working; it is not a second file.

`<brandkit>` is `../brand-kit/scripts/brandkit.py` next to this folder. Add the part from [brand-dna.template.json](../../pipeline-core/assets/brand-dna.template.json) as `"dna"` in `brand-kit.json`.

## Three ways in

1. **A website:** run [brand kit from a website](brand-kit-from-website.md) first; quoted copy and screenshots fill what they show, with status `observed`.
2. **Materials** (posts, films, a brand book, a folder of work): look at them. What returns in at least three pieces is a signature; what appears once is not.
3. **A conversation:** when there is little to look at, ask one question per message, at most five, and skip what is known: What did a customer last thank you for? What do you do that others in your trade do not? Which brand, in any field, would you be ashamed to be confused with? When does a customer need you, and what happened an hour before? What must never appear under your name?

Then write a proposal and let the user correct it. Correcting is easier than inventing.

## What to write

| Field | Good | Not yet |
| --- | --- | --- |
| `essence` | "Honey that says which meadow it came from" | "High-quality natural honey" |
| `audience` | a person in a situation | an age range |
| `difference` | a true fact only this brand can state | "passion", "experience" |
| `belief` | what it would defend when it costs something | a slogan |
| `character` | each trait with its limit: "calm, never sleepy" | "modern, professional" |
| `signatures` | what is recognised without the logo: `kind` is `visual`, `motion`, `sound` or `words` | the logo itself |
| `imagery` | `show`, `light`, `avoid` | "nice photos" |
| `movement`, `sound` | how things move and stop; music, voice, silence | "dynamic" |
| `sounds_like`, `never_sounds_like` | two or three whole sentences each | adjectives |
| `used`, `decisions` | ideas already made; what the client decided and why | discussion |
| `status` | per field: `approved` by the user, `observed` in their materials, `proposed` by Studio | |

Never invent a fact, a history or a customer to fill a field; leave it out and name it as missing. For a new brand without an identity, positioning comes first ([brand identity workflow](../../workflow-orchestrator/references/brand-identity-workflow.md)).

## Tools

```sh
python3 <brandkit> check brand-kit.json                  # broken values, gaps, what the user has not confirmed
python3 <brandkit> card brand-kit.json --language en     # the brand on one page, to read, paste or send
python3 <brandkit> passport brand-kit.json --title "Spring reel" --language pl
python3 <brandkit> learn brand-kit.json --used "hive numbers as a lottery" --where "reel" --brand "Example Honey"
python3 <brandkit> learn brand-kit.json --decision "no mascot" --reason "too childish" --brand "Example Honey"
python3 <brandkit> pack brand-kit.json --out example-honey-dna.zip --without-notes
```

- **At the start of work for a brand:** look for `brand-kit.json` in the project, then `<brandkit> list` and `show "<Brand>" > brand-kit.json`. Read the card before ideas (`taste.py card --brand` prints it too).
- **`passport`** starts the [project passport](../../pipeline-core/assets/passport/README.md) from the brand, or fills only the empty fields of an existing one: colours, fonts, movement, light, signatures, sound, don'ts, facts and used ideas. FrameMotion, FrameCut, Open Assets and Toolbox read it there and need nothing else. What the user has not confirmed is left out and named.
- **`learn`** after a direction is made or the client decides something; it also saves a new revision when `--brand` is given.
- **`pack`** makes one ZIP to give to a colleague, a printer or another assistant: the kit, the readable card, `DESIGN.md`, `tokens.css`, logos and only the fonts whose licence allows sharing. For someone outside the team use `--without-notes`. For a designed PDF use [`brand_guide.py`](../../delivery-documentation/scripts/brand_guide.py), which gives the DNA its own page.

## Using it for ideas

The DNA is the material for step 2 of the [ideation method](../../pipeline-core/references/ideation-method.md), not a template. One direction can grow from the difference, one from a signature, one from the audience's moment. Cover the logo in the result: if a rival could sign it, one signature is missing. A campaign may break a rule on purpose; say which one and why, and let the user decide.

## Whose data it is

Kits stay with the user: in the project folder and in `~/.framecore-studio/brand-kits` on their computer (`BRAND_KIT_ROOT` moves it), one folder per brand. Nothing is uploaded, nothing goes into the plugin or a public repository, and one client's kit is never used or mentioned in work for another. What the *client* decided goes here; what the *user* likes goes to their [taste memory](../../studio-workstyle-profile/assets/taste/README.md). A cloud or chat computer is deleted after the session: give the user the ZIP.
