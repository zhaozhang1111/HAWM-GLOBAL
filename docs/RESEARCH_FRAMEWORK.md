# HAWM research framework

## Core question

How do population, dynamic human presence, economic activity, and the physical environment co-evolve, and under what conditions can their future states be predicted?

## State variables and evidence

Maintain separate variables for:

- resident population;
- dynamic presence/activity;
- economic activity;
- built-environment stock and change;
- land-cover and natural-environment state;
- observation quality and uncertainty.

Do not collapse these into a single “human activity” value before testing their distinct meanings.

## Candidate spatial supports

Use EPSG:6933 equal-area grids at 500 m and 1 km as candidate common supports. Preserve each source's native grid and geometry. A resampled grid is a derived estimate, not a new observation.

## Research sequence

1. Data provenance, licensing, quality flags, and spatial/temporal harmonization.
2. Descriptive evolution: persistence, expansion, contraction, clustering, displacement, recovery, and polycentricity.
3. Traditional baselines: persistence, seasonal naïve, trend, autoregression, and panel models.
4. Spatiotemporal Transformer experiments.
5. Prithvi encoder evaluation with frozen and fine-tuned variants.
6. JEPA-style latent-state prediction and representation learning.
7. Strict temporal backtesting, spatial blocking, leave-region/country-out validation, few/zero-shot tests, modality ablation, uncertainty calibration, and independent validation.
8. Conditional scenarios for 2030, 2040, and 2050. Scenario outputs are conditional projections, not deterministic forecasts.

## Leakage controls

- Record the data product's production method and release version.
- Identify products reconstructed using later observations.
- Do not let future years, future boundaries, or target-derived features enter training.
- Separate spatial units and buffer neighbouring units where spatial autocorrelation may leak information.
- Treat overlapping nested grids as dependent samples.
- Report both aggregate and local change accuracy.
