# 0003. Data for development and validation

- **Status:** Accepted
- **Date:** 2026-12-03

## Context
There is no client data yet. We need realistic data to explore and build the
model (ADR 0002, criteria 1-3), and data with a known truth to check that the
method recovers each channel's effect (criterion 4).

## Options considered
1. **Meridian's simulated data** – realistic structure, in the format
   Meridian expects, with regions for later geo-lift work; the parameters
   used to generate it are not published, so it cannot check recovery.
2. **Our own generator with known parameters** – checks recovery, and can
   create hard cases on purpose (correlated channels, a channel with no
   effect); exploring data we designed ourselves teaches little.
3. **Both** – Meridian's data to explore and build the model; our generator,
   built after the exploration so it mimics what we saw, to test recovery.

## Decision
Option 3.

**Development data:** simulated datasets from
[google/meridian](https://github.com/google/meridian) (Apache-2.0), pinned to
commit `a2b553cfd059563c16f5cc9d051b99058d9eb7ff`, folder
`meridian/data/simulated_data/csv/`:

| File | Grain | SHA-256 |
|---|---|---|
| `geo_all_channels.csv` | 40 regions x 156 weeks | `d9ee016f7cd21f5c90b50da10a794af91a372b69f881d3caa266edd41fdafbf6` |
| `national_all_channels.csv` | 156 weeks | `d001b91e494a90d9c88923df6cbd15fd73af132c3609c424daaea3c57c69803a` |

Weeks from 2021-01-25 to 2024-01-15. Columns: 5 paid channels (impressions
and spend), 1 organic channel (impressions), promotion, 2 controls
(competitor sales, sentiment), conversions, revenue per conversion and, in
the regional file, population. Revenue (conversions x revenue per conversion)
is the KPI for ROI, to be confirmed in the exploration.

**Synthetic data:** a generator in `src/` with known adstock, saturation and
ROI per channel, written after `01_eda`; the recovery test lives in `tests/`.

## Rationale
Exploring realistic data first makes the generator realistic too, so the
recovery test is demanding rather than convenient. Pinning a commit and
checksums keeps every run on exactly the same data.

## Consequences
- Data is not committed (`data/` is git-ignored): the ingest stage downloads
  the pinned files and verifies their checksums.
- National or regional modelling is decided in the notebooks.
- Real client data later only needs to meet the same data contract.
