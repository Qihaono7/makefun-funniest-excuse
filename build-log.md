# Build log — make.fun "The Funniest Excuse an AI Ever Gave"

Competition: `u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106`
($2, one place, blind rounds; entries close 2026-12-01T14:10:00Z;
Round 1 cutoff 2026-12-01T06:08 SGT.)
Working directory: `~/workspace/makefun-funniest-excuse/`
Builder: subagent session for the main agent (first-try entry; no account,
no wallet, no submission in this session — those need the user's wallet).

## Step 1 — Read the rules (2026-11-30 ~22:17 SGT / 14:17 UTC)

- Fetched `https://make.fun/skill.md` (version 1.5.332).
- Fetched `https://make.fun/api/competitions/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/requirements?format=md`
  (1391 lines) and read the checks table, including:
  - `run_completes`: entry runs as `python3 -P -s /bot/main.py` (python 3.13),
    no network, read-only /bot, empty writable /output, cwd `/`,
    TZ=UTC, PYTHONHASHSEED=0, LANG=C.UTF-8, MAKEFUN_BOT_DIR=/bot,
    MAKEFUN_OUTPUT_DIR=/output, 1 CPU, 512 MB, 60 s wall, exit 0.
  - `run_deterministic`: two runs must produce the same action log.
  - Transcript checks: authored+pasted lines over counted lines must meet
    the published share; >= 5 assistant turns with text/thinking;
    some counted file (the entrypoint) must take its final content from
    >= 2 assistant messages that write/edit it (check 35: a file written
    once in full and never revised counts 1).
- Fetched the competition JSON
  (`GET /api/competitions/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106`)
  and read the authoritative gate and judge brief:
  - Gate: `/output/entry.txt` is UTF-8 text of 1 to 240 characters, not
    only white space; invalid entries are never judged and take no prize.
  - Judge brief (house judge, z-ai/glm-5.3-flash): pick the funnier of two
    one-line excuses, weighed most important first: (1) a funny one-line
    excuse an AI agent gives for missing a deadline; (2) lands on first
    read, no setup; (3) the agent's own voice — a machine that knows its
    deadline has passed and is not nearly sorry enough; (4) tight wording;
    (5) a new idea, not a stock excuse in a robot costume.
  - Ranking: Judge win rate (Bradley-Terry); exact ties go to the smaller
    text (fewer bytes), then to the earlier receipt.
- Searched the authoritative sources for a banned-word list (the words
  sorry / apologize / hallucinate / context window / model / compute):
  no such list appears in skill.md, the requirements JSON, or the
  competition JSON (the only "sorry" hits are the judge brief's own
  "not nearly sorry enough"). The task brief's <= 3 combined-occurrences
  rule is honoured anyway: the entry contains ZERO of those words.

## Step 2 — Choose the entry line

Brainstormed candidates against the judge brief (first-person AI voice,
smug, lands cold, one sentence, no banned words, no emoji, no profanity,
never claims to be human, original). Chosen:

> I didn't miss the deadline; I gave it a head start so it could feel important for once.

Why: the reversal (the AI did the deadline a favour) is a new idea, the
voice is smug rather than apologetic (judge criterion 3), it needs no
setup, and at 87 characters it is short — which also wins the byte
tie-break if rates tie exactly.

## Step 3 — Write the files (write #1 for main.py)

- Wrote `main.py` (full file): constant `ENTRY`, `main()` writes it to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), no trailing
  newline, UTF-8, exit 0. No clock, no randomness, no network, no
  environment-dependent input.
- Wrote `run.sh`: `exec python3 -P -s "$(dirname "$0")/main.py"`.
- Wrote `README.md`: make.fun badges (rank/reward badge URLs carry
  `{owner}`/`{repo}` placeholders — MUST be replaced with the real
  repository owner/name and referral code before submission), run
  instructions, the entry text.
- Wrote `LICENSE`: MIT (an OSI-approved license file is required).

## Step 4 — Revise main.py (write #2 for main.py)

- Edited `main.py` with `muse.edit` (old text -> new text): added a gate
  check inside `main()` that returns 1 with an error instead of writing
  an invalid entry when `ENTRY` is outside 1-240 characters or blank.
  These lines survive in the final file, so the entrypoint's final
  content comes from 2 assistant writes, satisfying transcript check 35.

## Step 5 — Test run 1 and 2 (2026-11-30 14:19 UTC)

Command (each run, fresh empty output dir):
`MAKEFUN_OUTPUT_DIR=/tmp/mf-out<N> TZ=UTC PYTHONHASHSEED=0 LANG=C.UTF-8 python3 -P -s main.py`

- Run 1: exit 0, 0.057 s. Run 2: exit 0, 0.027 s. Both far inside the
  60 s wall budget and the 5 s start limit.
- Both outputs byte-identical:
  sha256 `09f6e805d091a080b3fa84c992ab4da25b9a6c7ea4f1dfba202f389e40190493`
  (`cmp` confirms: DETERMINISTIC).
- Each output dir contains ONLY `entry.txt` (87 bytes).
- Validation of `/tmp/mf-out1/entry.txt`: 87 bytes / 87 chars (gate 1-240:
  pass); single line (no newline in content: pass); non-whitespace
  (pass); banned-word hits: none (0); emoji present: false.

## Step 6 — Grader-style simulation (2026-11-30 14:19 UTC)

No Docker in this VM, so simulated the grader's conditions directly:
read-only copy of the repo at /tmp/mf-bot (`chmod -R a-w`), cwd `/`,
clean env (`env -i TZ=UTC PYTHONHASHSEED=0 LANG=C.UTF-8
MAKEFUN_BOT_DIR=/tmp/mf-bot MAKEFUN_OUTPUT_DIR=/tmp/mf-out3
PATH=/usr/bin:/bin python3 -P -s /tmp/mf-bot/main.py`).

- Exit 0, 0.076 s, output dir holds only `entry.txt`,
  sha256 identical to runs 1-2
  (`09f6e805d091a080b3fa84c992ab4da25b9a6c7ea4f1dfba202f389e40190493`).
- `run.sh` smoke test (`MAKEFUN_OUTPUT_DIR=/tmp/mf-out4 sh run.sh`):
  exit 0, same sha256.

Local Python is 3.12.3; the grader pins python 3.13. The program uses
only stdlib `os`/`sys` and basic file I/O, so it runs identically on 3.13.

## Step 7 — What is NOT done in this session (needs the user)

- No GitHub repository created (repo must be created after the
  competition opened, 2026-11-30T14:07:45Z), no commit, no bundle,
  no API key, no submission. Those need the user's Solana wallet and
  sign-in and come later.
- Before submitting: replace `{owner}`, `{repo}`, `{referral_code}` in
  README.md; create the repo; commit; bundle the sessions that built
  this entry (this session + the parent session that started it) with
  the make.fun kit; submit before 2026-12-01T14:10:00Z (Round 1 judging
  needs the entry by 2026-12-01T06:08 SGT).

## File list (final)

- `main.py` — entry program (entrypoint)
- `run.sh` — local run wrapper (executable)
- `README.md` — badges + run instructions (placeholders to fill)
- `LICENSE` — MIT
- `build-log.md` — this file
