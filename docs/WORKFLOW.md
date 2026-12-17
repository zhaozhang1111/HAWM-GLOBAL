# Standard data workflow

1. Discover and document an official dataset.
2. Check licence, version, native resolution, years, reconstruction method, and quality flags.
3. Download to `raw/<theme>/<region>/<dataset_id>/`.
4. Preserve the original archive and compute SHA-256.
5. Validate file integrity and metadata.
6. Register source files in the catalog.
7. Upload a curated package to Zenodo if redistribution is permitted.
8. Add DOI and exact filenames to the catalog.
9. Process to native-quality intermediate data.
10. Harmonize to EPSG:6933 500 m and 1 km candidate grids, retaining source-native data.
11. Run tests and create a processing manifest.
12. Store derived products separately and record lineage.
13. Run baseline experiments before advanced models.
