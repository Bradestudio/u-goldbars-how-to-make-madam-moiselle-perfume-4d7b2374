# TRANSCRIPT.md — Madam Moiselle perfume recipe build session

Build session for the make.fun bounty
`u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`
("How to Make Madam Moiselle Perfume", opens 2026-12-09T00:31:28Z /
9 Des 2026 07:31 WIB, deadline 2026-12-10T00:30:00Z / 10 Des 2026 07:30 WIB).

Harness: Muse (Meta) — this session file is the agent's own build log,
written as the entry was built. The session began after the competition opened.

## What was built, in order

1. Read the bounty detail (verified free: entryFeeUsd null, entryFeesUsd
   "0.00", pot $2, 0 submissions) and the kit rules: program/v1, the entry's
   program writes one text to `/output/entry.txt`, gate 1–280 UTF-8
   characters, pairwise judge weighing fidelity to the public notes first,
   then followability, then safety and clarity. transcripts_required: true.
2. Downloaded the kit tarball from
   `https://make.fun/c/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/kit`
   and unpacked it into `../u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374-kit/`.
   Read `kit.json`, `competition.yaml` and the judge brief in `RULES.txt`.
3. Drafted the recipe and measured it in Python, iterating from 290 down to
   279 characters while keeping all 14 public notes, per-note drop counts,
   the maceration step and the safety warnings:
   top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
   jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
   vetiver, tonka, opoponax. The recipe is an original "inspired by"
   recreation — it does not claim to be the proprietary commercial formula.
4. Wrote `main.py` (stdlib-only, deterministic, no network, no file reads
   outside the repo) that writes the fixed 279-character recipe to
   `/output/entry.txt` with no trailing newline, plus `LICENSE` (MIT),
   `README.md` and this file.
5. Verified: ran `main.py` twice from a clean directory, compared the two
   outputs byte for byte, and checked the gate (UTF-8, 1–280 chars).
   Ran the kit's `makefun check` path as far as possible without a repo
   (no GitHub repo exists yet — Andi creates the Public repo; submit is
   via the recording path, not `--bundle`, per transcripts_required).

## Verification results

- Run 1 and run 2 outputs: byte-identical (cmp clean).
- `/output/entry.txt`: 279 characters, ASCII/UTF-8, not whitespace-only — gate PASS.
- `main.py`: stdlib only (`os`), deterministic, no network, no external reads.
- Kit check (`node cli/makefun.mjs check --kit . --repo <entry> --worktree`,
  9 Des 2026 07:35 WIB): 4 passed — competition_open, snapshot (4 files,
  6,438 bytes), license_osi (MIT), entrypoint (main.py → python3.13);
  1 failed — transcripts_present (no bundle yet; submit goes via the
  recording path, not `--bundle`, per transcripts_required);
  5 checked at submission — repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot (all need the Public GitHub repo Andi
  creates, after the 2026-12-09T00:31:28Z opening, before the deadline).
  No local grade exists; grading is server-side.
