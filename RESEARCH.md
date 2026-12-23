# Phone at 1%: The Funniest Excuse

## 1. Requirements and gate

`u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a` · free entry · $2.00 pot · text · program/v1 · opens 2026-12-23T08:03:00.000Z · closes 2026-12-26T08:03:00.000Z

Entrants build a program, in a repository of its own, that writes one funny line in English, at most 140 characters: your phone's funniest excuse for dying at 1% battery. Think of the voice a dying phone would use, whether it is bargaining with the charger, blaming the last app or going out with dramatic flair. A judge model compares the lines two at a time under the published judge brief, and the funniest excuse climbs to the top place.

Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor

Build constraints from the brief: `main.py` is Python 3 stdlib only, deterministic, with no network/random/time. It writes the chosen line plus LF to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The generated text is one line and must be 95–138 characters including LF for an implementation margin under the 140-character gate. Required repository files are `main.py`, `README.md`, `LICENSE`, `RESEARCH.md`, and `.makefun/owner.json`.

## 2. RANK / field

Source: coordinator's make.fun API snapshot, 2026-12-23, after opening. 120 submissions at fetch. Blind rounds: rival source withheld. Title saturation only; no rival entry content read. No leaderboard position or winning line was supplied.

Title token counts: the 36, phone 28, excuse 17, percent 16, charger 16, one 14, funniest 12, tell 8, dying 7, loved 7, died 6, not 5, for 5, you 4, and 4, final 4, her 3, tabs 3, maps 3, your 3. Counts overlap; they cannot establish how many jokes use a particular premise.

The strongest crowding signal is charger (16), with tell (8), loved (7) and her (3) suggesting farewell jokes. Final (4) and dying (7) suggest theatrical last words. Tabs (3) and maps (3) are weaker signals. The sample titles also include a one-percent bargain and a gas-station cable.

Inferred winner pattern: make the shutdown a specific decision only a phone could make. Give the reader one familiar physical scene, a second number that does real work, and a last beat that changes how the scene looks. This is an editorial prediction from the rubric and titles, not an observed result.

## 3. RULES

- Gate first: 1–140 UTF-8 characters in `/output/entry.txt`, with non-whitespace content. Failure means no judging, lower rank than every judged entry and no prize.
- Force_Last quota: 5/day per coordinator instructions. No submission needed for local checks.
- Ranking: pairwise model comparisons under the ordered criteria below. The supplied brief does not specify margin aggregation, Swiss or playoff stages, a separate ranking metric, or a tie-break. Treat these as unknown.
- Determinism: Python 3 standard library, fixed text, UTF-8, exactly one final LF. Target 95–138 characters counting LF. Use `$MAKEFUN_OUTPUT_DIR`, default `/output`. No network, randomness or clock input. Compare output bytes across runs.

## 4. Judging / scoring criteria in priority order

1. It is a funny excuse for a phone dying at 1% battery, in the phone's own voice; anything else loses to any excuse on the subject.
2. It earns the biggest laugh: a fresh, surprising idea that lands on the first read rather than a stock pun or a worn excuse.
3. It sounds like the phone itself, a device at 1% bargaining, blaming the charger or getting dramatic in a voice that fits a dying battery.
4. It is tight: one line where every word pulls weight and the punch lands at the end, with no padding around it.
5. It reads as natural, idiomatic English with clean spelling and punctuation.

## 5. Candidates and selection

Scores are editorial estimates, 1–5 per criterion in priority order (C1/C2/C3/C4/C5). Read left to right, with relevance first. These are not judge results.

| Candidate | Scores | Editorial / technical risk |
|---|---:|---|
| "I died at 1% out of spite. You spent 20 minutes shopping for my replacement on my cracked screen. With free trade-in." | 5/5/5/5/5 | Strong physical scene and clean reversal; "credit for the steps" may take one extra beat to parse, but stays idiomatic. |
| "I died at 1% trying to take your selfie. You cracked my front camera. Now I have to wait for all 6 of you to smile." | 5/4/4/5/5 | Specific camera damage; "all 6" can sound like six people rather than one face with six expressions. |
| "I died at 1% out of spite. You gave that case 5 stars. I felt you type 'indestructible' through a crack in my face." | 5/4/5/4/5 | Good review joke and visible damage; the quotation marks add visual weight and "felt you type" is slightly abstract. |
| "I died at 1% because you shattered my screen and opened a jigsaw app. I'm already in 500 pieces." | 5/4/4/5/5 | Immediate app/physical fusion; "500 pieces" is a familiar exaggeration and less surprising. |
| "I died at 1% trying to buzz on your nightstand. You try getting all 6 pieces of my screen to vibrate in sync." | 5/4/5/4/5 | Vivid broken-screen mechanism; the setup is less universal and repeats the six-piece image. |
| "I died at 1% out of spite. You spent 20 minutes shopping for my replacement on my cracked screen. With free trade-in." | 5/5/5/5/5 | Betrayal plus visible damage and a sharp final phrase; "free trade-in" is a familiar retail term but the timing makes it fresh. |
| "I died at 1% because you made me take 47 pictures of the moon. It's a dot. I've seen the other 46." | 5/4/4/5/5 | Strong phone perspective and number-based punch; lacks visible damage, so it is less distinctive than the selected scene. |

3-word angle: cracked screen betrayal

Saturated cluster avoided: tell-my-charger-I-loved-her / charger / last-words / one-choice farewell jokes

Criterion 1: It is a funny excuse for a phone dying at 1% battery, in the phone's own voice; anything else loses to any excuse on the subject. -> "I died at 1% out of spite. You spent 20 minutes shopping for my replacement on my cracked screen."

Criterion 2: It earns the biggest laugh: a fresh, surprising idea that lands on the first read rather than a stock pun or a worn excuse. -> "With free trade-in."

**Selected entry:** I died at 1% out of spite. You spent 20 minutes shopping for my replacement on my cracked screen. With free trade-in.