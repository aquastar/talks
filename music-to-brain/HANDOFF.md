# Handoff: BIBM 2026 keynote (start here)

Moved 2026-11-16 from aquastar/music-to-brain into aquastar/talks/music-to-brain/ (topic folder). Deck: 2026-12-01-bibm-dallas/ (rename the folder to the real day once known, before the link goes out).

Updated 2026-11-15 (evening). Title chosen by him: "Music That Plays the Brain" (no subtitle).

## 2026-12-01 draft 5 (start here)
- Deck: music-to-brain/2026-12-bibm-dallas/, 49 main slides, build python3 -I src/compose.py, checks tools/orphan_check.js and tools/overlap_check.js (both 0).
- Order: Opening (hymns, how far from home demo, chord, march, pleasure causal ladder, helix, chord map), Why now (hearing loss, music as medicine, surgery pain forest, small trials shrink, registry 5% results, NIH history), map, Read, Model, Write.
- New slides from the music medicine research (reports/音乐医学代表性工作.md in the session, notes in research_notes/音乐医学代表性工作/): surgery forest, small vs big trials, registry, causal ladder, heart rate, Cheung saddle, metronome RAS, EEG closed loop for sleep.
- Advisor (Fable) suggestions not taken because he decided otherwise: helix and chord map stay in the opening, NIH history stays in the main line. Taken: closing line on the registry slide, heart rate in Read, Prediction slide to backup.
- Verify before the talk: Ferreri, Mas-Herrero, Mallik effect sizes (abstracts only), Putkinen 2025 binding direction, Li 2025 n, Movive FDA listing, HOPE numbers.

## 2026-11-26 draft 1 from the colloquium (start here)
- Deck: music-to-brain/2026-12-bibm-dallas/ (day TBD, rename to YYYY-MM-DD before the link goes out). Build: python3 -I music-to-brain/2026-12-bibm-dallas/src/compose.py. Thumbs: NODE_PATH=$(npm root -g) node tools/thumbs.js, then python3 tools/thumbs_resize.py (needs reveal.js 5.1.0 in /tmp/claude-0/rv).
- compose.py takes the colloquium index.html (head, CSS, scripts, music slides by headline) and adds new slides. 30 main slides, outline in 2026-12-01-bibm-dallas/docs/outline-v2.md, rail: Opening, Why now, Read, Model, Write, Close.
- New: null trials (HOPE numbers from news only, verify), what works (InTandem, adaptive RAS, Lenire), Read (Postolache, MAAS), Write gap (Bashivan, Tuckute, verify PDFs), three In progress m2b results from the findings page (Bach readout transfers 29/29, real Bach vs continuation 96% vs 51%, steering +4.3 semitones).
- Open: his "离家多远" demo (not found, he will upload), music2brain files still uploading, steering style audio, a pass with presentation-craft and the overlap check.

## 2026-11-19 outline source: RIT CS colloquium (his instruction)
He says the colloquium deck already sets the keynote outline: use its opening and Part 2. Source: graph-inside/2026-11-19-cs-colloquium (docs/storyline-zh.md, src/talk.py, src/music.py, thumbs/).
- Opening to reuse: "Knowledge is not only text" (5), music generator is a language model with a pitch helix (6), chord map follows music theory (7).
- Part 2 spine to reuse in order: hearing loss epidemic (20), sound acts on the brain (21), music as medicine, which part does the work (22), new idea is a new edge (24), Für Elise tiny graph (25), 88 keys into 12 (26), Occam 70.2% (27), steering leaves a style easily (28), IDyOM and the brain (29), live EEG demo view=talk (30), brain read as a graph (31), plan judged by the brain (32), close with QR (33).
- Drop for Dallas: Rochester map (23) unless as a one line partner ask. Keep keynote extras that the colloquium lacks: brain song cold open, MusicGen dial audio, closed loop and prescription.
- Next: port these into 2026-12-01-bibm-dallas/src/slides.html, rerun measure.sh, then continue RSI from r14 against the new outline.

## Current state (v9, after 10 RSI rounds)
- Build: python3 -I 2026-12-01-bibm-dallas/src/build.py, full check: 2026-12-01-bibm-dallas/src/measure.sh OUTDIR (fails on overlap, more than one orange item, underfilled slides, small text, wrong act order, over the time budget).
- Spine: cold open with the song decoded from the brain, hymn story, "which one is Beethoven" quiz, bold claim (Vision), three steps, Acts 1 to 5, interactive EEG demo (eeg-demo, fallback shared/eeg_demo_fallback.webm), one honest catch slide, clinic with a metronome tap along, thesis as "my view", Für Elise dial, MusicGen tempo dial (generated for the talk, 59, 100, 158 bpm), his steering and style results, prediction, closed loop with a sound mock up, prescription card, close that replays the brain song. About 26 min of slides, 32 to 35 with audio, demo and room moments. Rigor slides in Backup.
- RSI run, scores and final report: aquastar/zhiqian-knowledge-base claude/skills/rsi/runs/2026-11-15_bibm-keynote (report_final.md).

## Open for him
- Steering audio (same piece with a style removed vs intact) for the strongest Act 5 moment.
- His EEG result: run the group level control with an untrained model, confirm nuisance regressors.
- Items marked "To confirm with Zhiqian" in the speaker notes. 70.2 vs 70.9 Markov accuracy.
- A timed rehearsal.

## 2026-11-15 rebuild (latest)
- Deck rebuilt from source: edit 2026-12-01-bibm-dallas/src/slides.html, then run `python3 -I 2026-12-01-bibm-dallas/src/build.py` (writes index.html, checks for dashes and semicolons, lists missing images). src/original.html is the 2026-11-14 deck, reused SVG slides are pulled from it with {{OLD:headline words}}.
- Opening now follows his rules: cover (animated Für Elise dots), hymn question, four result previews with figures and audio, three findings forecast. No self introduction, no Thank you slide. Close = hymn callback + three contributions + partner ask.
- Recurring field map (5 arrows: encode, decode, compare, treat, control) before each block, generated by build.py ({{MAP:...}}).
- Running example: Für Elise opening. src/fur_elise.py makes per note surprise, audio for shuffled, order 1 chain (seed 29) and real versions (shared/audio/fe_*.mp3).
- Real paper figures in shared/figs/papers (Bellier incl. CC BY audio, Di Liberto, Kern, Mischler, Pepino, Nozaradan, Norman-Haignere 2022, Denk). Dementia forest plot drawn from the real Cochrane 2025 SMDs.
- Verified: Koelsch 2014 Nat Rev Neurosci, Nozaradan 2011 J Neurosci, MusicLM 280k hours, Cochrane dementia numbers (cognition SMD 0.19, CI -0.02 to 0.41, low to very low). Denk is Nat Commun 2025, not 2026.
- Still open: 70.2% vs 70.9% Markov accuracy (his latest run), Jacobsen 2015 figure (OUP blocked, slide uses own diagram), Salimpoor figure (not open access), steered layer bars are illustration only.

## Background (2026-11-14)

## The talk
- Keynote at the 1st AI4BioSig Workshop, IEEE BIBM 2026, Dallas, Dec 1 to 4 (workshop day and slot length still TBD on the site, ask organizers Haoteng Tang or Li Zhang at UTRGV). Plan for about 45 to 60 minutes.
- Audience: biomedical signal people (EEG, ECG, MRI). They know EEG well, not generative models.
- Form chosen: a viewpoint keynote, not a tutorial or a survey dump. He has not given a keynote before.

## Throughline (agreed)
"The bottleneck in music and brain research is not the measurement but the stimulus. Generative models make music an experimental variable."
Title: Music You Can Experiment On. Five acts: 1 why music, 2 what we can see, 3 seeing is not understanding, 4 the clinic (thesis stated here, two thirds in), 5 music you can experiment on, close returns to the opening AD hymn image.
The five acts are my own blend (Freytag frame, Duarte what is vs what could be, information gap openers, callback ending). Alternative: three part Problem, Insight, Path forward.

## Files
- docs/survey-music-and-brain.md: the full Chinese survey he was very happy with (also in Claude Docs artifact https://claude.ai/artifact/8muKCT3rAJGMXFVSY94e6r and in the knowledge base at research/music-brain-survey.md). Evidence grades A, B, C, items marked 未本次核验 still need checking.
- 2026-12-01-bibm-dallas/index.html: current deck, 38 slides, Reveal.js, local reveal in shared/reveal.
- shared/: style.css (house style v2), fonts, fe-chain.html (Für Elise Markov animation), figs, audio.

## Status: he judged the deck too rough (2026-11-14). Rebuild the details, keep the structure.
What was wrong (my fault, I did not load the presentation-craft skill or his slide memos first):
1. Mostly hand drawn text boxes, almost no real images. He requires real images: paper figures, author photos, journal covers, experiment photos.
2. Missing from his rules: results previews right after the cover and a forecast of three findings in the first 5 minutes, a recurring map of the field shown before each work, one running example, about 5 slides per work with figure plus key message plus short TL;DR, end on contributions plus a collaboration ask (not Thank you), overlap checks.
Before any edit: load the presentation-craft skill, read claude/memory/slides-house-style.md, feedback-talk-structure.md, feedback-slides-figure-first.md and claude/skills/presentation-craft/visual-style.md in aquastar/zhiqian-knowledge-base.

## Blocker: images
The old session's workspace could not download from arxiv.org, journals.plos.org, elifesciences.org, europepmc.org, ncbi.nlm.nih.gov, upload.wikimedia.org, github.io (proxy refused). He is opening a new session, ideally with those domains allowed in claude.ai Settings, Capabilities. First check with curl that they are reachable. If not, ask him to drop PDFs or screenshots into the repo.

## Placeholders and checks on the slides
- Bellier 2023: original vs reconstructed audio and electrode map (CC BY).
- Pepino 2025: performance vs alignment scatter.
- Mischler 2025: replace my simplified layer to region slide with the paper figure if readable.
- Steered layer bars are illustration only, no data.
- 70.2% Markov accuracy comes from the CS talk deck, an older note said 70.9%, confirm with his latest run.
- Verify: Koelsch 2014, Nozaradan 2011, MusicLM training data wording, Cochrane dementia cognition certainty (low to very low).

## Related
- RIT CS department talk (Nov 19): aquastar/graph-inside-generative-models, same house style, shares the music material.
- Repo is public, GitHub Pages must be enabled by him (main, root). I cannot change repo settings from a session.
