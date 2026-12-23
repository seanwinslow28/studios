# Review pages and the scorecard

Anything Sean rules on, every studio, every checkpoint, is a review page made with the page maker. It lives in the brain, so there is one copy for every studio: `~/Code-Brain/SWCB/tools/page-maker/`. Read its `README.md` before your first page. It says which kind of page fits which question, how to make one, and how to check it.

## What every page has

- **One question,** as the headline, with the answers on the first screen.
- **The lead's pick,** marked on its answer, with the reason and the honest case against it. In a scorecard's spot-check, say what you think in its line.
- **The work itself:** the real thing, rendered or run, never a description. A fix is shown as before and after.
- **Every visible change to something Sean approved,** on the page and not in a fold.
- **"I can't tell",** a box for his own words, and a button that copies his answer for the chat.
- Everything else in folds at the bottom, with a plain list of what was left out.

A studio that teaches as it works adds one fold, "What a strong designer would notice" (or director, writer, product lead): three to five plain lines.

Name each page file `review-<what>.html` and keep it in the job's folder, beside the JSON it was made from.

Before Sean sees a page, run the page maker's `look.py` on it, look at every photo it saves, and have someone who didn't write the page check its facts.

## The scorecard

Every job ends with one short scorecard page, after Sean approves the work. The page maker has a kind for it, `score`. It takes him under two minutes:

1. **How good is it?** Great, good, okay, or not good.
2. **Will you use it?** Yes, maybe, or no.
3. **What would you change?** Offer three or four suggested answers drawn from this job, each a real thing that happened ("fewer review rounds before the look was right", "the front door asked too many questions", "a better tool for the sound"), plus his own words. Suggested answers make it quick; they're never the only choice.
4. **One spot-check**, now and then: one call the fresh check made during the job, for Sean to agree or disagree with.

Keep his answers in the job's decisions record. A note that keeps coming back across jobs is how a taste rule gets proposed, and how the kit learns what to change.

## Where the house style lives

- **The rules Sean decided:** `~/Code-Brain/SWCB/docs/pages/DESIGN.md`.
- **The page maker:** `~/Code-Brain/SWCB/tools/page-maker/`. If the folder isn't there, the brain on this machine is on an older copy. Tell Sean; don't switch it, and don't write a page by hand instead.
