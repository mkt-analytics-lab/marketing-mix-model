# 0002. Problem framing and how the model is judged

- **Status:** Accepted
- **Date:** 2026-12-03

## Context
Marketing teams split their budget across channels without knowing what each
channel actually contributes. Platform-reported conversions overlap and favour
each platform, and user-level attribution loses most journeys to privacy
restrictions. A marketing mix model (MMM) estimates each channel's
contribution from aggregated weekly data (spend, impressions, sales,
controls), without tracking users.

- **User:** head of performance or media planner (advertiser or agency).
- **Decision supported:** how much to invest in each channel next period.
- **Questions to answer, with uncertainty:** contribution and ROI per channel,
  marginal ROI, response (saturation) curves, and the effect of moving budget
  between channels.

This repository is the measurement engine. A separate repository
(`marketing-measurement-agent`) will answer these questions through an LLM
agent that queries this engine's results.

The goal, the credit each channel deserves, is never observed. Two models can
predict sales equally well and still split the credit between correlated
channels in opposite ways, so prediction alone cannot tell them apart.

## Options considered
1. **Predictive accuracy only** (error on held-out weeks) – standard in ML,
   but blind to how credit is split between channels.
2. **Predictive accuracy plus checks on the credit split** – plausibility,
   stability and recovery of a known truth; more work, but it tests what the
   business actually uses.

## Decision
Option 2. A model is good enough to serve only if it:

1. **Predicts held-out weeks** – chronological holdout (the latest weeks),
   never a random split. Metrics: MAPE and R².
2. **Is plausible** – non-negative media effects, ROI in a plausible range,
   diminishing returns.
3. **Is stable** – estimates do not swing when refit with a few more weeks.
4. **Recovers a known truth** – the same training code recovers each
   channel's ROI on synthetic data with known parameters (ADR 0003).
5. **Agrees with experiments** – later, geo-lift results check and calibrate
   it.

Numeric thresholds are set in `notebooks/02_baseline.ipynb` once the data is
known, and recorded in an ADR before any model is promoted.

**Model ladder** – each step must beat the previous one on these criteria:
- **B0**: trend, seasonality and controls, no media (what sells anyway).
- **B1**: regression with adstock and saturation per channel (candidate v0).
- **Meridian**: Bayesian MMM, later, as challenger to B1.

**Work order:** notebooks (`01_eda`, `02_baseline`, `03_recovery`), then
modular code in `src/` with MLflow and tests, then production.

## Rationale
In classification, the evaluation metric measures the goal itself. In an MMM
it only measures total sales, which is necessary (a model that misses the
total is wrong) but not sufficient. The other criteria check the credit split
where it can be checked: plausibility always, synthetic data for the method,
experiments for reality.

## Consequences
- The template's promotion rule (a single predictive metric) must be replaced
  by these criteria: a later ADR, before the first promotion.
- The template's random train/test split must become chronological.
- The template's example (classification data, logistic regression,
  `/predict` API) is replaced step by step. Whether the MMM needs an online
  API or precomputed results for the agent is decided later, in an ADR.
