# Showing Sean design options

When Sean has to choose between design options, he gets a review page made with the page maker: one question, every option big on the first screen, and the lead's pick marked. Read this before putting options in front of him, and before choosing between a review page, the picker skill and the Claude Design canvas.

## What it's best at, and when something else wins

A review page is for a **ruling**: Sean looks, picks, and copies his answer back into the chat. It is the house pattern for every checkpoint, so he already knows how to read it. An option can be a picture, a film, a sound, a writing sample, or a working web page he opens right there and tries.

Two other ways to show options beat it in their own cases:

- **The picker skill, when the options move.** It builds three to five working versions behind a small switch, one at a time at full size, and Sean flips between them live. A screenshot can't show a scroll effect, a hover or a page change, and Sean is "a sucker for scroll effects and reveals". It runs only when Sean calls it himself, so the lead offers it and he starts it.
- **The Claude Design canvas, when there are many screens or the direction is still loose.** A canvas puts many live screens side by side on one board, and Sean points at what to change. That wins early, when he is reacting rather than ruling, and when the options are whole sets of screens. The canvas keeps the design on Anthropic's servers and counts toward the Claude plan's usage.

A good rhythm is to explore on the canvas or the picker, then put the two or three survivors on a review page for the ruling. The ruling is what gets recorded.

## Setup

The page maker lives in the brain: `~/Code-Brain/SWCB/tools/page-maker/`. Its `README.md` is the guide, and `craftwork/guides/review-pages.md` says what every studio's page has. Use the `choose` kind for "which of these?" and `each` for "which take of each thing?". Keep the JSON, the pictures and the finished page in the job's folder.

```bash
python3 ~/Code-Brain/SWCB/tools/page-maker/make.py page.json
uv run ~/Code-Brain/SWCB/tools/page-maker/look.py review-page.html
```

The first makes the page, or lists what to fix. The second opens it at desk and phone size, by day and by night, tries it, and saves photos to look at.

## Getting the pictures right

- **Real screenshots of the real build.** Taken from the running page, not mock-ups or generated pictures. Sean judges the thing itself.
- **The same moment in every option.** First screen against first screen, the same content, the same day or night. A full-length picture of a long page shrinks to a thin strip; show the first screen, and a second picture of the key moment if the option has one.
- **Show the phone too.** Put each option's phone screen in the evidence below, side by side.
- **Cut from the top, and check the cut.** Some cropping tools take the middle. One early test showed "Project one" where the name should have been.
- **Label by what each option is.** "One still screen", not "Option 1".
- **Describe each picture in words,** a short plain line of what is in it, for a screen reader.

## Working versions

- **A page that is one file can go inside the review page.** Give the option a `page` and a picture of it, and Sean opens it there with nothing to host. If it loads fonts or scripts from the web, those won't be there offline, and the page maker says so.
- **A page served from the Mac works only on that Mac.** To open on his phone it has to be inside the review page or online, and putting it online uploads the work: ask Sean first, unless the job already agreed it.
- **Say what to do on the live page.** "Scroll slowly past the name" tells him where the difference is.

## Making options truly contrast

Options that differ only in colour or wording waste Sean's time: flipping between them teaches him nothing, and he ends up choosing a tint.

- **Give each option one axis of its own.** An axis is the single way it differs: the layout, the story the scroll tells, the density, the mood, how it moves. If two options would share the same answer on every axis, they are one option.
- **Name each in a phrase that rules the other out.** "One still screen" and "a long scroll" can't both be true. "Clean" and "modern" can.
- **Keep everything else the same.** Same name, same projects, same pictures, same quality. The only thing Sean should see changing is the axis.
- **Make every option one the lead would defend.** A weak option planted to make the pick look good is a foil, and Sean will see through it.
- **Two to four options.** Two when the choice is a fork, three when the space is wide.
- **Pull contrast from the shelf.** The shelf runs from pole to opposite: Segerman's quiet first layer against Lando's loud long scroll, Poor Charlie's calm against Igloo's spectacle. A job that names no look starts with two or three contrasting entries from it.
- **Tie the pick to Sean's own words.** A pick with no reason is just the lead's taste.

## Where it goes wrong

- **A clean check is not a good page.** It catches errors and sideways scroll, not a crop that missed the point. Look at every photo.
- **Options that move, shown as stills.** If the difference is the motion, use the picker, or put the working page or a film in the option.
- **A page that asks two things.** One question per page. A second choice gets its own page.
- **Writing the page by hand.** If the page maker can't do something, say so to Sean and leave it alone.

## Safety

- **Nothing is sent by the page.** Copy my answer puts his words on the clipboard; Sean pastes them.
- **The page is one file and carries its own font,** so opening it contacts no other site. A working version inside it might, if it loads anything from the web.
- **Putting it online is not automatic.** Showing it as a private Claude page, or hosting a live version, uploads the work. Ask Sean first.

## More details

- **The picker skill** is `prototype-variants`; its facts (three variants by default, up to five, one at a time at full size, user-invoked only, prototype removed after the choice) are from its own skill file. It was not run.
- **The Claude Design facts** are from the tool list. The canvas was not tried for this guide.
- **History:** until December 2026 this guide described the brain's first page template. The lessons above on cropping and contrast come from its test on November 17, 2026.
