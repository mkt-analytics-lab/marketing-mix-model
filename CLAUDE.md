# CLAUDE.md – Marketing Mix Model

Context for AI assistants (Claude) working in this repository.

## Project context

Marketing mix model (MMM): estimates the contribution and ROI of each
marketing channel from weekly aggregated data, to help a head of performance
or media planner decide how much to invest in each channel.

- **Scope:** measurement engine. A separate repository
  (`marketing-measurement-agent`) answers questions through an LLM agent
  using this engine's results.
- **Evaluation:** prediction on held-out weeks is necessary but not
  sufficient; the credit split must also be plausible, stable and recover a
  known truth on synthetic data (ADR 0002).
- **Data:** Meridian's simulated datasets, pinned by commit and checksum, and
  our own generator for recovery tests (ADR 0003).
- **Current phase:** exploration in `notebooks/` (`01_eda`, `02_baseline`,
  `03_recovery`). The template's example classifier is still in `src/` and is
  replaced step by step.

## How we work (collaboration rules)

- This is a learning-oriented project: **work iteratively, step by step**.
  Do not generate the whole project or large blocks of code at once.
- For every design decision: present the options, explain the *why*
  (trade-offs, metrics, methodology) and **wait for the owner's decision**
  before writing code.
- Record every significant decision as an ADR in `docs/adr/` (copy
  `0000-adr-template.md`).
- If something cannot be done (missing access, tool, data), **stop and say
  so** instead of working around it.
- Explanations in Spanish; code, comments, commit messages and docs in English.

## Engineering standards

Follow `docs/mlops_blueprint.md`. Key rules:

- Code lives in `src/marketing_mix_model/`; notebooks are for exploration only.
- Feature logic lives ONLY in `features/` and is used by training and serving.
- Every data source has a contract in `data/validation.py` with tests.
- Models need behavioural tests (MFT / INV / DIR) in `tests/model/`.
- Parameters go in `configs/config.yaml`; environment values and secrets in
  `.env` (never committed).
- Before declaring work done: `uv run poe check` must pass.

## Commands

```bash
uv sync                  # install
uv run poe check         # lint + tests (same as CI)
uv run poe format        # auto-format
uv run poe pipeline      # full pipeline
uv run poe serve         # API on :8000
uv run poe               # list all tasks
```
