# Memory: how talks are organized and made

Read this before doing anything in this repo. When Zhiqian gives a new rule about talks, add it here in one line with the date, and remove rules he replaces. Keep it short.

## Layout (decided 2026-11-16)
- One folder per topic, one folder per version inside it: `topic/YYYY-MM-DD-venue/`. Example: `graph-inside/2026-11-19-cs-colloquium/`.
- Topic names are short and name the research line, not one talk title: `graph-inside`, `ai-literacy`.
- Version names are the date the talk is given plus a short venue: `gccis-phd`, `cs-colloquium`, `faculty-meeting`. Folders then sort by date.
- `topic/index.html` redirects to the latest version. Update it whenever a version is added. That gives one stable link per topic, `aquastar.github.io/talks/topic/`.
- The root `index.html` and `README.md` list every topic with its versions, newest first. Update both with every new version.
- A talk that spans topics goes under the topic it is mostly about.
- `shared/` holds what more than one topic uses (style module, fonts, people photos, book covers, small demos). Move a file there the second time it is needed, not before.
- Planned after Nov 19 2026: a slide library per topic (`topic/slides/`, one function per slide, picked by name) so versions share slides instead of copying them, and `topic/figs/` for paper figures.

## Versions
- A version that has been given is frozen. Do not edit it after its date, except to fix a broken link or a missing file, and say so in the commit message. Improvements go into the next version.
- A new version starts from the previous one (copy the folder, or later, pick from the slide library). Rename the copy to its own date and venue first.

## Moving an existing talk repo in
- Use `git subtree add --prefix=topic/version <repo url> main` so the history comes along.
- Talks already given: keep the original repo untouched (his decision for neural-networks-to-networks and ai-literacy-faculty).
- Talks not yet given, and outdated outlines or drafts: move them in, update them, check every page online, and then delete the original repo. Deleting is done by a local agent after he confirms, never from a cloud session.
- After a move, search for hardcoded old paths and URLs, rebuild, and open the live pages to check that nothing returns 404.

## Talks made with students (decided 2026-11-16)
- Only one talks repo, this one. Never give students access to it.
- A tutorial or talk made together with students lives in its own repo, one repo per tutorial, and only the students on it are added as collaborators of that repo. Example: aquastar/uq-dynamical-networks (WSDM 2026, IEEE BigData 2026).
- After each delivery, copy the version that was given into this repo as `topic/YYYY-MM-DD-venue/` and freeze it, with the co-presenters and the original repo named in its README and on the index page. The homepage links to the copy here.
- The original repo and its links stay. The next version is made there again, then copied here after it is given.

## Publishing and links
- GitHub Pages deploys from `main`, root folder. Live site: https://aquastar.github.io/talks/
- Push every deck change to main by default, without asking (his rule 2026-11-30): he reviews only on the live site, never locally or from text. Still ask before pushing anything that is not a deck under review (repo rules, other people's files).
- Share the version link for an event and the topic link for a homepage or signature.
- His homepage (repo aquastar/zhiqian-ai, src/pages/teach.astro, also research.astro and index.astro) links talks only through this repo: the topic link as "Slides (latest)", each event to its version link. Add the new event there whenever a version is added. Old links already given out at events stay as they were (2026-11-16).
- Every talk listed on his homepage gets a cover screenshot thumbnail (his rule 2026-11-30): 640x360 WebP in zhiqian-ai/public/talks-thumbs/<topic>.webp, set as thumb in talks.astro. Without a browser, koopman-seizure/2026-12-02-bibm-dallas/src/make_thumb.py rebuilds the cover as SVG. Regenerate it when the cover changes.
- A link that has been shared must keep working. If a folder is renamed after its link went out, leave a small redirect page at the old path.

## What a cloud session cannot do
- It cannot create or delete GitHub repos or change Pages settings. Give him a prompt for an agent on his own computer, then push once the repo exists.
- The cloud shell cannot reach cdnjs, so screenshots load reveal.js from a local npm copy.

## Making slides
- The full rules are in his knowledge base: aquastar/zhiqian-knowledge-base, `claude/skills/presentation-craft/` (SKILL.md, visual-style.md, reference.md). Those win over this list.
- Never use em dashes, en dashes or semicolons, in slides, notes or messages. Ranges use "to". American spelling.
- Talk with him in short Chinese. Slides in English.
- No overlaps, ever (his rule 2026-11-18, very important, a frequent mistake): text must not overlap text, and no line, arrow or path may cross text. Check every changed slide in a screenshot at every fragment step, and run graph-inside/2026-11-19-cs-colloquium/tools/overlap_check.js before pushing. It also reports intended overlays (a card drawn over a card, staff lines through notes), so read each hit, do not ignore it.
- Nothing clipped (his rule 2026-11-18, a frequent mistake): a highlight frame, label, arrow or image must sit fully inside its drawing and the slide. A frame drawn at the very edge of an SVG gets cut off. overlap_check.js also reports anything that runs past its svg or the slide.
- Complex pictures are found, not drawn (his rule 2026-11-18): a brain, a neuron, an experiment setup or anything a little complex comes from a paper figure, an official illustration or a public domain image, recolored to the palette, never drawn by Claude. Claude draws only simple diagrams.
- Real images next to our drawings: paper figures, book covers, photos of the people quoted. Find and download them yourself when the host is reachable, put the credit in the speaker notes, and ask him only when a site blocks scripted access. Never invent a quote.
- Numbers come only from the published version of a paper, read from the PDF. Unfinished work is labeled In progress and never counted as a result.
- Time: about 2 minutes per slide with content. A one hour slot means about 50 minutes of talking and about 30 main slides. The rest goes to backup slides under the down arrow, with one line or one number left on the main slide.
- The Esc grid shows thumbs/NN.png. After any slide change, regenerate them: NODE_PATH=$(npm root -g) node tools/thumbs.js, then python3 tools/thumbs_resize.py (in the deck folder), and commit the thumbs with the change (his note 2026-11-18, they were stale).
- Before pushing, screenshot every changed slide and look at it: no overlap, no clipped text, no empty boxes, no 404 in the browser console.

- One style for a question or a key point (his rule 2026-11-18, fixed, style B): a light orange box (#FDEFE3) with a thick orange bar on the left (7 px, #F76902), one line of dark text, only the key words bold orange (#C45200). In the Nov 19 deck: keybox() and kw() in src/talk.py. Use it for every research question and every key statement.
- In quotes, the non key words are light gray (#B9B2A8) and only the key words are orange bold on a tint (#FBD3B4) with an orange underline (his rule 2026-11-18, made stronger the same day because the first version was too faint).
- Colors (his rule 2026-11-18): one palette for the whole deck. Warm neutrals, RIT orange as the only accent (the one thing to look at), RIT slate #4C5B66 as the only second hue, red only for a wrong answer. No per domain colors (no teal for language, no purple for music), label the domain in words instead.
- Last slide of every talk (his rule 2026-11-18): a QR code to this deck's own URL (made with segno, checked by decoding a screenshot) and the line "or zhiqian.ai, then Talks". He ends the talk on that slide so people can scan.
- Honest labels: a figure we bring in from elsewhere keeps its own name (for example the Tonnetz). Our reading of it (a knowledge graph) is said aloud, not written as if the paper called it that.
- No cropped paper titles or paper figures on slides (his rule 2026-11-18): plots in papers are drawn by code, so redraw them in the deck palette from the paper's numbers, and put the citation in the ref line. A title crop is redundant. Photos, book covers and illustrations that cannot be redrawn stay.
- Results as counts people can see (his note 2026-11-18): a row of small cards (caught vs checked for nothing) beat bars plus a figure crop.
- Our own work is always marked (his rule 2026-11-19): one loud orange tag at the top right, "Our work · Published, SDM 2026", "Our work · In progress" and so on, the same on every slide that shows our papers.
- Slide numbers on every deck by default (his rule 2026-11-30): small, light gray, bottom left, "7 / 17" on main slides and "Backup 7.1" under the down arrow. Drawn inside each slide (span.pg added at build time), not the reveal.js slide-number widget, which he did not see. See koopman-seizure/2026-12-02-bibm-dallas/src/build.py.
- Esc and O open a flat grid of all slides, never the reveal.js default overview (his rule 2026-11-30): main slides 6 per row fitted to the screen, backups in their own row, all fragments shown, click or arrows plus Enter to jump. Reusable code: koopman-seizure/2026-12-02-bibm-dallas/overview.js (live clones, no thumbs needed), set overview:false.
- Our own paper talk centers on the paper (his note 2026-11-30): its key techniques, figures and results get most of the slides. Use the paper's drawn diagrams (architecture, task illustration) as they are, redraw its bar charts and curves in the deck palette.
- Titles fit on one line (his rule 2026-11-30): a short headline of at most about 1150 px at 40 px ET Book, and anything more goes into a one line subtitle under it (title | subtitle in slide(), class sub). The KSNet build asserts the width. Never a two line headline.
- Speaker notes carry the detail (his rule 2026-11-30): the spoken script first, then a "背景（排练用，不用念）" list in Chinese that answers every question he asked about the slide (data, definitions, sources with exact wording, likely audience questions). Slides get only small label fixes, never long new text, because he speaks the rest himself. Helper withbg() in koopman-seizure/2026-12-02-bibm-dallas/src/part1.py.
- Speaker hints stay in the notes (his note 2026-11-19): never write "(down arrow)" or other navigation hints on a slide, the audience cannot use them.

## Log
- 2026-11-16: music-to-brain moved in from aquastar/music-to-brain (subtree, full history), deck at music-to-brain/2026-12-01-bibm-dallas/ (day TBD, rename before the link goes out), shared/, eeg-demo/ and stimuli/ at topic level. Old repo to be deleted by a local agent after he confirms.
- 2026-11-16: repo created with graph-inside (Oct 2, Nov 19) and ai-literacy (Nov 3).
- Not every slide needs a key statement box at the bottom (his note, Nov 19). Use the space for richer details: numbers, origins, events.
- Defaults for every conference talk (his rule 2026-11-30): the RIT logo, large on the cover and small at the top right of every other slide (file: shared/logos/rit_logo_full.svg, extracted from rit.edu). The cover must show the topic at a glance. No orphan words (his rule, basic): titles run full width first, and if any title or text block ends with a single word on its last line, rewrite the text or widen its box. Never balance or shorten lines to hide it. Check with tools/orphan_check.js (copy in music-to-brain/2026-12-bibm-dallas/tools), which must report 0. A reference line says what the cited work shows, not only author and year.
- Affiliation on every talk (his rule 2026-12-01): Department of Computer Science, then Golisano College of Computing and Information Sciences (with the RIT logo). No 'Our work' or 'In progress' badges on slides: say in progress in the reference line and the notes.
- When his message starts with a number (for example "9 why dementia" or "#9"), the number is a slide number in the deck being worked on. (2026-12-01)
- Talks index (index.html at repo root) matches the zhiqian.ai/talks look (his rule 2026-12-02): no navigation bar, one row per deck with year, title, kind badge, event pill, one line description, and a title slide thumbnail in _thumbs/. Add a row and a thumbnail for every new deck, drop superseded drafts from the list.
- Never paste a screenshot of a paper's title and authors on a slide (his rule, repeated 2026-12-02). Show the paper's idea with our own diagram, and cite it in the reference line.
- The talks list exists in two places that must stay in sync (his rule 2026-12-02): aquastar.github.io/talks (index.html here, the complete list) and zhiqian.ai/talks (repo aquastar/zhiqian-ai, src/pages/talks.astro, thumbnails in public/talks-thumbs). Every new or renamed deck goes into both, same title, venue, date and thumbnail.
