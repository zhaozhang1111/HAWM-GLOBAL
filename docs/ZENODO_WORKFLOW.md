# Zenodo workflow

## Recommended record strategy

Create separate Zenodo records for logically coherent data packages, for example:

- `HAWM-FIN-POP-STAT-2015-2025`
- `HAWM-FIN-VIIRS-MONTHLY-2015-2025`
- `HAWM-FIN-LANDCOVER-2018-2024`
- `HAWM-HMA-HELSINKI-2017-2018`

Do not place all global data into one enormous record. Keep packages independently citable and replaceable.

## Upload steps

1. Sign in to Zenodo using the account you control.
2. Create a new upload.
3. Add the original files without altering them.
4. Enter title, creators/provider, publication date, version, description, keywords, licence, and related identifiers.
5. Include source attribution and the original provider's terms.
6. Publish only after checking redistribution permission and removing restricted/personal data.
7. Copy the DOI and record URL into `data/catalog/datasets.csv`.
8. Download the published files once and verify their SHA-256 against the local originals.

## Versioning

Use a new Zenodo version for corrections to the same curated package. Use a new record for a materially different dataset or source. Never silently replace an original source file.

## Credentials

Do not commit Zenodo access tokens. If API uploads are later automated, store the token in a local environment variable or secret manager. Never place it in Git, notebooks, logs, or chat messages.
