# Final Q3 checks, 2026-12-09 (gpt-5.4, reasoning high; same setup as 2026-12-08)

Changes since the 94-question set of 2026-12-08 (e2fa3ac):
1. Withdrew weak entries against the thinking-off stand-in (Sonnet 5, wrong on < 2 of 3 tries):
   proxies d101 d129 d131 d132 d138 d163 d270 d327 (re-screen q3/roundw/screen_report.md) and
   31 bank entries (logs/q3bank-*thinkoff-*-judge.txt).
2. Round 4 (q3/round4): 95 authored, 85 check PASS, thinking-off screen via claude -p (single try
   first under --gate after 14:00; t2/t3 only after a wrong t1): 13 qualify. Reviewed (Opus red
   team + blind solve) and added: R4-009 015 019 020 030 034 062 085 094. Held back: R4-013,
   R4-028 (last-digit, C3 risk). R4-018 and R4-026 added, then dropped for the B1 cap (below).
3. Well-formedness audit of 66 (wellformed.md): 57 NONE, 9 flagged. Neutral adjudication
   (adjudication.md): 7 well-formed; Q3-628 MALFORMED (withdrawn); Q3-338 well-formed but its key
   stopped at the normal equations: completed with M = (O^T R^-1 O)^-1 O^T R^-1, checked by
   check_Q3-338.py (PASS; whitening solve, BFGS objective, stationarity, unweighted map differs).
4. Official diversity on 66 (n66/): PASS with B1 = 34.8%. After withdrawing Q3-628 the B1 share
   would exceed 35%, so the last-digit B1 entries R4-018 and R4-026 were dropped.
5. Official diversity on the final 63 (diversity.md): PASS. B1 33.3%, C3 58.7%, clusters 7.9%.

Final Q3 set: build/q3_section.md, 63 questions (9 proxies + 54 bank entries).
