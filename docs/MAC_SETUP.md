# Mac setup

The commands below create a local working copy. Replace the example paths if your external SSD uses a different volume name.

## 1. Install prerequisites

```bash
brew install git git-lfs python@3.11
git --version
python3.11 --version
git lfs version
```

## 2. Clone the public repository

After creating `HAWM-GLOBAL` on GitHub:

```bash
mkdir -p ~/Projects
cd ~/Projects
git clone https://github.com/YOUR_GITHUB_USERNAME/HAWM-GLOBAL.git
cd HAWM-GLOBAL
```

## 3. Create a Python environment

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Create data workspace on external SSD

```bash
mkdir -p /Volumes/HAWM_DATA/HAWM/{raw,processed,cache,models,experiments,logs}
```

If the SSD is not named `HAWM_DATA`, change the path. Keep large files outside the Git repository.

## 5. Configure local data root

```bash
cp .env.example .env
```

Edit `.env` and set `HAWM_DATA_ROOT=/Volumes/HAWM_DATA/HAWM`. The `.env` file is ignored by Git.

## 6. Verify a downloaded file

```bash
python scripts/checksum.py /path/to/file.tif
```

Record the resulting SHA-256 in the dataset manifest.

## 7. Commit metadata and code

```bash
git add README.md docs data/catalog code scripts tests
git commit -m "Initialize HAWM data infrastructure"
git push -u origin main
```

Do not use `git add .` until you have checked `git status` and `.gitignore`. Never commit raw data, `.env`, tokens, or large model weights.
