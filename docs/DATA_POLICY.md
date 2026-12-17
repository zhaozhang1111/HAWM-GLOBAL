# Data policy and provenance standard

## Required metadata

Every dataset must have a unique `dataset_id` and the following fields recorded where applicable:

- title, provider, official landing page, direct download URL;
- DOI, version/release date, retrieval date;
- licence and attribution requirements;
- geographic coverage, temporal coverage, temporal frequency;
- native resolution, units, nodata and quality flags;
- native CRS and geometry/grid definition;
- data nature: `observation`, `administrative_statistic`, `model_estimate`, `reconstruction`, or `scenario_projection`;
- whether future information or later observations were used in reconstruction;
- file names, byte sizes, SHA-256 checksums;
- Zenodo record DOI and local relative path;
- processing lineage and known limitations.

## Missingness and zeros

Never assume an absent grid cell is zero. Distinguish:
- observed zero;
- nodata;
- outside product coverage;
- suppressed/confidential value;
- invalid observation;
- not yet acquired.

## Licence

Check the licence for each source and each redistributed file. A public URL does not automatically grant redistribution rights. Preserve attribution and citation text. Do not upload restricted or personal data to a public Zenodo record.

## Raw and derived data

- Raw source files are immutable.
- Derived products receive a new dataset ID and processing version.
- Record exact code commit, parameters, source checksums, CRS, grid origin, resolution, and nodata policy.
- Keep source and derived products in separate directories and Zenodo records when practical.

## Quality control

Before a dataset is accepted:
1. verify archive integrity;
2. compute SHA-256;
3. inspect raster dimensions, CRS, transform, nodata and units;
4. check temporal labels and duplicate records;
5. compare totals against authoritative published statistics where possible;
6. document all unresolved discrepancies.
