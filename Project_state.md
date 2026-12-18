# Project State: Dalai Lama Lineage Study

> **Last updated:** 2026-12-17
> **Current phase:** build
> **Overall health:** green

---

## 1. Goal
A 50-chapter daily study on Tibetan Buddhism through the Dalai Lama (Gelug) lineage — each chapter: verified source text, discussion, application — grounded in cited, verifiable web sources. Delivered as a public GitHub repo.

## 2. Current Status
### Done
- [x] Project scaffold (chapters/, research/extracts/, docs/) with git on `main`
- [x] Citation ledger reset: research/ledger.json (HERMES_CITATION_LEDGER)
- [x] Parent research sweep: 34 sources registered (ids [1]–[34]); core pages extracted to research/extracts/
- [x] research/source-bank.md — verbatim-anchored quote bank + reuse rules
- [x] curriculum.md — 50 chapters / 8 parts, per-chapter anchor + seeds
- [x] TEMPLATE.md — fixed chapter structure and citation rules

### In Progress
- [ ] Drafting waves: chapters 1–50 (10 waves × 5 chapters, one subagent per wave, exclusive file ownership)
  - [x] Wave 1 (ch 01–10) drafted + mechanically verified: 10/10 quotes substring-verified, footnotes paired, all PASS
  - [x] Wave 2 (ch 11–20) drafted + mechanically verified: 20/20 all PASS (zero warnings)
  - [x] Wave 3 (ch 21–30) drafted + mechanically verified: 30/30 all PASS (zero warnings)
  - [x] Wave 4 (ch 31–40) drafted + mechanically verified: 40/40 all PASS (zero warnings)
  - [x] Wave 5 (ch 41–50) drafted + mechanically verified: 50/50 all PASS (zero warnings)

### Not Started
- [x] Parent mechanical verification per wave (structure, footnote pairing, quote substrings, blocked domains)
- [ ] sources.md (ledger-rendered Sources for repo)
- [ ] README.md final (Phosphorus voice), LICENSE-note file
- [ ] gh repo create dalai-lama-lineage-study (public), push main

## 3. Architecture & Key Decisions
| Decision | Rationale | Date |
|---|---|---|
| Chapters as NN-slug.md, fixed TEMPLATE | Mechanical verification + clean reading order | 2026-12-17 |
| Footnote URL style, not shared ledger ids, inside chapters | Skill rule: children never write the ledger; parent aggregates URLs | 2026-12-17 |
| Anchor quotes pre-verified in source-bank.md (extracts on disk) | Prevents invented scripture quotes | 2026-12-17 |
| Exoteric scope; tantra historical-only | Lay daily study; matches public sources | 2026-12-17 |
| Waves of 5 children (not 6) | Provider session-limit headroom (429 lesson) | 2026-12-17 |

## 4. Blockers & Risks
- Risk: child quote drift → parent substring-checks every quoted span against research/extracts/ files per wave.
- Risk: kr.dalailama.com mirror pages die → chapters may cite canonical dalailama.com news pages instead; verify per fetch.

## 5. Next Step (only ONE)
> **Next:** Resume: dispatch wave 3 (children 21–25 and 26–30) per docs/NEXT-STEPS.md §2.

## 6. Environment & Tooling Notes
- Ledger: research/ledger.json via HERMES_CITATION_LEDGER (skill: grounded-citations, scripts/sources.py).
- gh auth: active (drwjkirkpatrick-web, repo scope). Default branch `main`.
- Extracts cache: ~/.hermes/cache/web → copied into research/extracts/.

## 7. Recent Session Log
- 2026-12-17: Scaffolded project; parent sweep (34 sources); wrote source-bank, curriculum, template, state.
- 2026-12-17: Waves 1–2 drafted by 4 children (ch 01–20); both waves mechanically verified (all PASS); paused at user request — handoff in docs/NEXT-STEPS.md.
- 2026-12-18: Wave 3 resumed: dispatched two subagents for ch 21–30. Parent fixed formatting drift (`/` → `\` in blockquotes, removed unused footnotes, corrected paraphrased quotes). All 10 chapters PASS verifier. Committed.

## 8. References
- Curriculum: curriculum.md
- Template: TEMPLATE.md
- Bank: research/source-bank.md
- Resume handoff: docs/NEXT-STEPS.md
