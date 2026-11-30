# Q1 blind API cross-check (2026-11-27)

Solver: gpt-6.2-astra (high reasoning), one fresh call per problem, problem statement only (page image attached for figure problems).
Judge: gpt-6.2-astra (medium), comparing final answers only.

Of 147 solver requests, 67 returned replies and 80 returned HTTP 429. All 67
judge requests returned HTTP 429. The table records judge status: MISSING means
the solver request failed before judging. No problem received a verdict.

| Problem | Figure | Verdict | Judge note |
|---|---|---|---|
| easy 01 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| easy 02 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| easy 03 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| easy 04 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| easy 05 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| easy 06 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| easy 07 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 01 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 02 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 03 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 04 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 05 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 06 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 07 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 08 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 09 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 10 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 11 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 12 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 13 | false | MISSING |  |
| medium 14 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 15 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 16 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 17 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 18 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 19 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 20 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 21 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 22 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 23 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 24 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 25 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 26 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 27 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 28 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 29 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 30 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 31 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 32 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 33 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 34 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 35 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 36 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 37 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 38 | false | MISSING |  |
| medium 39 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 40 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 41 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 42 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 43 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 44 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 45 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 46 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 47 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 48 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 49 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 50 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 51 | false | MISSING |  |
| medium 52 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 53 | false | MISSING |  |
| medium 54 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 55 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 56 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 57 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 58 | false | MISSING |  |
| medium 59 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 60 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 61 | true | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 62 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 63 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 64 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 65 | false | HTTPERROR: HTTP ERROR 429: TOO MANY REQUESTS |  |
| medium 66 | false | MISSING |  |
| medium 67 | false | MISSING |  |
| medium 68 | false | MISSING |  |
| hard 01 | false | MISSING |  |
| hard 02 | false | MISSING |  |
| hard 03 | false | MISSING |  |
| hard 04 | false | MISSING |  |
| hard 05 | false | MISSING |  |
| hard 06 | false | MISSING |  |
| hard 07 | false | MISSING |  |
| hard 08 | false | MISSING |  |
| hard 09 | false | MISSING |  |
| hard 10 | false | MISSING |  |
| hard 11 | false | MISSING |  |
| hard 12 | false | MISSING |  |
| hard 13 | false | MISSING |  |
| hard 14 | false | MISSING |  |
| hard 15 | false | MISSING |  |
| hard 16 | false | MISSING |  |
| hard 17 | false | MISSING |  |
| hard 18 | false | MISSING |  |
| hard 19 | false | MISSING |  |
| hard 20 | false | MISSING |  |
| hard 21 | false | MISSING |  |
| hard 22 | false | MISSING |  |
| hard 23 | false | MISSING |  |
| hard 24 | false | MISSING |  |
| hard 25 | false | MISSING |  |
| hard 26 | false | MISSING |  |
| hard 27 | false | MISSING |  |
| hard 28 | false | MISSING |  |
| hard 29 | false | MISSING |  |
| hard 30 | false | MISSING |  |
| hard 31 | true | MISSING |  |
| hard 32 | false | MISSING |  |
| hard 33 | false | MISSING |  |
| hard 34 | false | MISSING |  |
| hard 35 | false | MISSING |  |
| hard 36 | false | MISSING |  |
| hard 37 | false | MISSING |  |
| hard 38 | false | MISSING |  |
| hard 39 | false | MISSING |  |
| hard 40 | false | MISSING |  |
| hard 41 | false | MISSING |  |
| hard 42 | false | MISSING |  |
| hard 43 | false | MISSING |  |
| hard 44 | false | MISSING |  |
| hard 45 | true | MISSING |  |
| hard 46 | false | MISSING |  |
| hard 47 | false | MISSING |  |
| hard 48 | false | MISSING |  |
| hard 49 | false | MISSING |  |
| hard 50 | true | MISSING |  |
| hard 51 | false | MISSING |  |
| hard 52 | true | MISSING |  |
| hard 53 | true | MISSING |  |
| hard 54 | true | MISSING |  |
| hard 55 | false | MISSING |  |
| hard 56 | false | MISSING |  |
| hard 57 | false | MISSING |  |
| hard 58 | true | MISSING |  |
| hard 59 | false | MISSING |  |
| hard 60 | false | MISSING |  |
| hard 61 | false | MISSING |  |
| hard 62 | false | MISSING |  |
| hard 63 | false | MISSING |  |
| hard 64 | false | MISSING |  |
| hard 65 | false | MISSING |  |
| hard 66 | false | MISSING |  |
| hard 67 | true | MISSING |  |
| hard 68 | false | MISSING |  |
| hard 69 | false | MISSING |  |
| hard 70 | false | MISSING |  |
| hard 71 | false | MISSING |  |
| hard 72 | false | MISSING |  |
