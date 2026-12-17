# HAWM-GLOBAL

**Global Human Activity Evolution and World Model**

Independent research repository for studying, reconstructing, and forecasting human activity evolution across places and time.

## Research scope

HAWM distinguishes four evidence families:

1. **Population** — census counts, gridded population estimates, age structure, and population change.
2. **Dynamic activity** — hourly or daily presence, mobility-derived aggregates, and activity rhythms.
3. **Built and natural environment** — buildings, land cover, impervious surfaces, and satellite observations.
4. **Economic activity** — employment, establishments, sectoral activity, and carefully qualified emissions proxies.

These are not interchangeable measurements. Every dataset must be labelled as an observation, administrative statistic, model estimate, reconstruction, or scenario projection.

## Repository rules

- GitHub stores code, documentation, metadata, manifests, and small derived examples. Do not commit large raw rasters or archives.
- Zenodo stores curated, versioned data packages and provides persistent DOIs.
- Local storage holds working copies, caches, intermediate rasters, model weights, and large experiment outputs.
- Preserve source files unchanged. Derived products must identify their inputs, processing code, parameters, CRS, resolution, temporal coverage, and checksum.
- Never encode missing observations as zero unless the source explicitly defines zero.
- Keep training, validation, and test partitions separated by both time and geography where appropriate.
- Do not use future-reconstructed products as historical prediction inputs without explicitly marking and excluding them from leakage-free backtests.
- Do not publish personal, sensitive, restricted, or licence-incompatible data.

## Start here

1. Read [`docs/DATA_POLICY.md`](docs/DATA_POLICY.md).
2. Read [`docs/ZENODO_WORKFLOW.md`](docs/ZENODO_WORKFLOW.md).
3. Register each dataset in [`data/catalog/datasets.csv`](data/catalog/datasets.csv).
4. Keep raw data outside Git; record its Zenodo DOI, source URL, version, licence, and SHA-256.
5. Follow [`docs/MAC_SETUP.md`](docs/MAC_SETUP.md) to initialize the local workspace.

## Current status

This is the initialized repository scaffold. It does **not** claim that any dataset has been downloaded, independently verified, or model-trained. Dataset rows marked `planned` are acquisition targets only.

## Citation

See [`CITATION.cff`](CITATION.cff). Cite individual source datasets and their Zenodo records in addition to this repository.
