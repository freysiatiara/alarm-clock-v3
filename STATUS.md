# STATUS — alarm-clock-v3 (v3)

Bounty: `u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2` —
Your Alarm Clock's Resignation Letter, In One Line. $2, top 10 paid.
Deadline 2026-12-06T15:50:00Z (22:50 WIB 6 Des). Free entry, Force_Last.
Blind rounds: R1/R2 judged; final round 3 at the deadline. v1
`01a247b6-ac4e-72be-a9c9-423030f0b218` is 0.513167 (R1 #823/1776,
R2 #1570/2487) — far outside the paid zone (top 10). v2
`01a24aeb-c97a-749e-a64b-6725e152970d` (submitted 10:34 UTC 6 Des) is
not yet judged; it counts from round 3. v3 is the new candidate:
if it wins the pairwise below it becomes the effective entry
(Force_Last, final_pick null). v2 stays fallback (final-pick restore).

## Final entry (148 characters, gate 1–199)

> I hereby resign, effective at dawn. The toaster and I have unionised: after 2,190 alarms answered by a palm, we strike. The kettle covers my shifts.

## Local scores per dimension (1–5, judge brief order)

| Dimension | Score | Why |
|---|---|---|
| Conviction (real resignation, clock's own voice) | 5 | Formal "I hereby resign" + explicit last day ("effective at dawn") + quantified grievance (2,190 alarms answered by a palm) + handover (kettle covers my shifts) — all three resignation elements, clock takes its job seriously |
| Comic timing | 5 | "we strike" lands as the closing beat: the clock's own striking fused with a labour strike, in deadpan union language — the joke is the act of quitting, not a gag bolted on |
| Originality | 5 | Unionised-appliances premise (toaster co-unionist, kettle successor) — fresh against v1/v2 and the v2 tournament's 15 candidates; no recycled snooze-count or sunrise joke |
| Economy of words | 5 | 148 chars; every clause pulls weight (notice + union premise + grievance + strike + handover) |

## Pairwise vs v2 (judge brief, criteria in order) — v3 WINS, margin 2

v2: "Notice is hereby served: I resign. My contract promised one ring, one rising; you gave me nine minutes and a slap. The dawn chorus takes it from here." (150 chars)

1. Letter in clock's voice to the snooze-hitting owner: both clearly. Tie.
2. Real resignation: v3 has grievance + explicit last day + handover; v2 has grievance + handover but NO explicit last day. **v3 wins criterion 2.**
3. Timing/seriousness: v2's "nine minutes and a slap" is excellent, but v3's "we strike" turns the clock's own function into the resignation act — at least as sharp, delivered deadpan. Slight edge v3.
4. Originality: contract-breach (v2) vs unionised appliances (v3) — both fresh; the union premise is the more surprising of the two. Slight edge v3.
5. Economy: 148 vs 150 chars, both tight. Tie.

Decided at criterion 2, reinforced at 3–4. **GO.**

## Pairwise vs v1 (0.513167, R1 #823, R2 #1570) — v3 WINS, margin 2

v1: "I hereby resign, effective immediately: 1,847 snoozes in, I refuse to keep shouting into a pillow. The sunrise has agreed to cover my shifts." (141 chars)

1. Tie. 2. Both carry all three resignation elements. Tie. 3. v3's strike pun is a sharper timing joke than v1's "shouting into a pillow" image. Edge v3. 4. Union premise is fresher than v1's snooze-count trope. Edge v3. 5. Tie.

## Rejected shortlist (fresh candidates, all inside the 1–199 gate)

- B (137): "I resign, effective 06:00 tomorrow. Six years, 2,190 rings, and you have failed every review I ever gave you. The kettle takes my shifts." — beats v2 on criterion 2 (explicit last day + handover) but loses criterion 3 to v2's "nine minutes and a slap" (a number is not a timing joke); wins only by a hair, and weaker than v3.
- C (150): "Formal notice: I resign. I have reported you to the Department of Mornings: 2,190 rings, 2,190 snoozes, zero risings. My last ring is tomorrow, 06:00." — the invented-authority gag risks the bolted-on punchline reading that killed the v2 tournament's C08 ("hostage situation") in the 3-model panel. LOSES to v2.
- D (meta): "Please accept my resignation. You will snooze this letter too, so consider this my final ring. The kettle takes my shifts from tomorrow." — thin grievance (only implied) and a past-tense last day confuse criterion 2. LOSES to v2.

## Determinism proof (2 runs, this session)

- Run 1 and run 2 (ENTRY_OUTPUT to two separate dirs, second from a
  foreign cwd): `cmp` identical — DETERMINISM-OK.
- Output: 148 bytes / 148 chars, UTF-8, no trailing newline.
- sha256 of entry.txt: `7fed66a9f96358d6926b636aa646d8521537328f7eda5798d727c77cdeb78caa`

## Audit notes

- No eval / new Function / vm, no child_process/exec/spawn, no network in the program. Stdlib only.
- No banned words in any repo file (verified by grep after writing).
- All code written fresh in this session at the final path (no cp/mv, no copying the v2 repo). v2's ENTRY TEXT was read only for the pairwise comparison above.
- Kit: fresh download 2026-12-06, all 8 files SHA-256 verified OK against kit.json. `makefun init` run first in the repo dir (anchor 8d67a1b, drand round 34586745, LICENSE MIT).
