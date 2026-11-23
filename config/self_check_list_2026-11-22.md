# Q1 self-check list (2026-11-22)

Prepared by Claude Opus 5.5 after supervising the 2026-11-20 Codex correction
pass. Solve each item yourself from `problems/_pages/page-NN.png` BEFORE
reading `q1/<tier>/NN.md`, then compare. Ordered by priority: the first group
holds the problems where all agents could share the same mistake.

## 1. Conventions and readings (models cannot settle these)
- [ ] Easy 6 (p.2), Ziegler-Nichols for e^{-s}/s. Uses 1st-ed. Table 10.1 constants. Check them in the book.
- [ ] Medium 2 (p.4), T/F: Bode phase from magnitude. Depends on whether a negative constant gain counts. Consider asking the TA.
- [ ] Hard 39 (p.37), bicycle reachability. Forward speed v0 >= 0 is assumed; the negative critical speed is now noted.
- [ ] Medium 60 (p.23), spring-mass. The answer keeps the plant's original DC gain; the review used unit DC gain.

## 2. True/false (no partial credit)
- [ ] Hard 18 (p.30)
- [ ] Hard 40
- [ ] Medium 3, Medium 4, Medium 6

## 3. Weaker original review
- [ ] Medium 52 (p.20), heat conduction. Same-agent red team. Check k_crit = e^pi.
- [ ] Medium 57 (p.22). Same-agent red team.
- [ ] Hard 1-8 (pp.27-28). Solution B was only a proof review. Short problems; best: H2, H5, H7, H8.

## 4. Designs (check by plugging the submitted controller in)
- [ ] Medium 10, 11, 12, 15 (pp.6-7): closed-loop poles stable, specs met.
- [ ] Medium 33 (p.13): the switching sequence reaches the target.
- [ ] Hard 17, 23, 24 (pp.30-32): stability, weighted-sensitivity bound.

## 5. Text changed 2026-11-20 (read the corrected Final Answer)
- [ ] Hard 67, Hard 69: new "show that" derivations.
- [ ] Hard 46, Medium 64, Medium 67: qualified side claims and new numbers.
- [ ] Hard 25, 31, 49, 63, Medium 17, 29, 56: one-sentence qualifications.

## 6. Spot-check from Hard 17-72
These began as single-pass answers (Gemini 3.8 Flash). Each was later re-derived
by Claude (2026-11-18) and Codex (2026-11-20). Spot-check the number-heavy ones:
- [ ] Hard 45, 55, 57, 71

## 7. Plots (answered in prose; check the description is complete)
- Easy 5; Medium 7, 13, 19, 26, 51, 52, 54, 64; Hard 23, 24, 50, 57, 66.
