# Trial frames

Before anything is built, the user sees one picture per direction and chooses with their eyes, not from a description. Each picture is the direction's **wow moment**: the one second people will retell.

## When

- **By default** for a film, ad, reel, animation, poster or campaign with an open brief, when code runs and a browser is there: in the same reply as the two or three [directions](../../references/ideation-method.md). A film that will be shot with a camera or a phone counts too: the frame shows its composition and light.
- **Offer instead of draw** when the user asked for a quick list of ideas: name each wow moment in words and end with one line, "I can draw one frame of each."
- **Skip** when the direction is already chosen, the brief is precise, the user said to go straight to the build, or the piece is one small thing that takes no longer than its frame.

## How

1. **Name the wow moment** of each direction in one sentence: what is seen and what changes. "The whole street lights up from one oven door", not "a spectacular reveal". A direction without one is not ready to be shown: give it an event or replace it.
2. `python3 frames.py init trial/ --frame 9:16`, then draw each `1.html`, `2.html`, `3.html` as a **finished still of that second**: this brief's words, the brand's colours and fonts, real light, depth and scale. SVG, canvas, CSS and three.js next to the page all work; so does a photo the user gave. One frame each, no animation, no storyboard.
3. Give the three an equal effort. A polished favourite beside two sketches is a decision made for the user.
4. `python3 frames.py sheet trial/` checks that each direction has a name, one concrete wow moment, its own picture and an answer to the [logo swap](../../references/ideation-method.md#6-test-before-showing) (`swap`: the words of the brief it is built on; `ask` once for the whole sheet when the brief names nothing beyond the category), and that exactly one is the [wild one](../../references/ideation-method.md#the-wild-one) (`breaks`). For safe-only work set `"wild": false` and leave every `breaks` empty. It renders them and writes `sheet.png`. It refuses pages that load from the network.
5. **Look at the sheet** before showing it. Cover the captions: is the moment still in the picture? Is the offer still in it? Is the wild one visibly the wildest, with its words covered too? Fix what is cut, unreadable or empty, at most twice; a frame that still does not show its moment is an honest sign about the direction, so say it.
6. Show the sheet with one line per direction, your recommendation and what the frames are: drawn in code to choose a direction, not the final quality. Say when the real film needs a camera, a generator or a photo to look like that.

A frame made with a paid image generator needs the user's yes for that cost first. Without a shell or a browser, describe each frame and say that it is a description.

## After the choice

The user may take parts ("the picture of 2 with the ending of 3"). Record the choice, the wow moment in the same words and the path of the chosen frame in the [project passport](../passport/README.md) (`idea.sentence`, an `assets` entry with the role `trial frame`, and `decide`), and in [taste memory](../../../studio-workstyle-profile/assets/taste/README.md) when it is on. The moment is then protected: the script, the board and the edit give it the most room, and nothing before it shows it early. The next stop is the [control frames](../../../workflow-orchestrator/references/studio-contract.md#control-frames-or-full-render) of the chosen direction.

FrameMotion has its own three directions with a control frame. When it takes over after this step, the direction is already chosen: hand it the passport, do not ask twice.

`frames.py` uses Python's standard library and an installed Chrome or Chromium, writes only into the folder you name and cuts the browser off the network.
