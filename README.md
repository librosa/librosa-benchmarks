# librosa-benchmarks

Longitudinal benchmark results and GitHub Pages site for [`librosa`](https://github.com/librosa/librosa).

## Repository Architecture

This repository is part of a hybrid [Airspeed Velocity (`asv`)](https://asv.readthedocs.io/) benchmarking setup:

- **`librosa/librosa`** owns the benchmark suite (`benchmarks/`), `asv.conf.json`, and GitHub Actions workflows:
  - `.github/workflows/asv-scheduled.yml` — runs weekly longitudinal benchmarks on `main` (and on published releases or manual dispatch), generates HTML reports, and pushes updated `results/` and `html/` here.
  - `.github/workflows/asv-pr.yml` — runs `asv continuous` on pull requests labeled `benchmark` and posts a comparison table directly to the PR.
- **`librosa/librosa-benchmarks`** (this repository) stores raw `asv` JSON results and rendered HTML output and deploys the static benchmark dashboard via GitHub Pages:
  - `results/` — raw `asv` JSON benchmark measurements and machine metadata.
  - `html/` — generated static `asv` web dashboard (published to GitHub Pages).
  - `.github/workflows/deploy-pages.yml` — deploys `html/` to GitHub Pages whenever `html/**` is updated on `main`.

## Running Benchmarks Locally

Run `asv` commands from a local checkout of [`librosa/librosa`](https://github.com/librosa/librosa):

```bash
# Install asv and virtualenv
python -m pip install asv virtualenv

# Record local machine metadata (once per machine)
asv machine --yes

# Validate benchmark discovery and syntax
asv check

# Fast smoke test on the current commit (results are not saved)
asv run --quick HEAD^!

# Benchmark the current commit and save results to .asv/results/
asv run HEAD^!

# Compare two commits (e.g., main vs. a feature branch)
asv continuous -f 1.15 -e main HEAD

# Render HTML dashboard and preview locally
asv publish
asv preview
```

> **Tip:** To minimize thread contention during local measurements, set:
>
> ```bash
> export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
> ```

## Required GitHub Repository Configuration

To enable automated longitudinal benchmarking and GitHub Pages publishing:

1. **Generate an SSH deploy key pair** (without a passphrase):
   ```bash
   ssh-keygen -t ed25519 -C "librosa-asv-benchmarks" -f librosa_benchmarks_deploy_key -N ""
   ```
2. **Add the public key to `librosa/librosa-benchmarks`:**
   - Go to **Settings -> Deploy keys -> Add deploy key**.
   - Paste `librosa_benchmarks_deploy_key.pub` and check **Allow write access**.
3. **Add the private key to `librosa/librosa`:**
   - Go to **Settings -> Secrets and variables -> Actions -> New repository secret**.
   - Name: `BENCHMARKS_DEPLOY_KEY`
   - Value: contents of `librosa_benchmarks_deploy_key`.
4. **Enable GitHub Pages on `librosa/librosa-benchmarks`:**
   - Go to **Settings -> Pages**.
   - Under **Build and deployment -> Source**, select **GitHub Actions**.
5. **Create the `benchmark` PR label on `librosa/librosa`** (if not already present) so maintainers can trigger PR regression checks via `.github/workflows/asv-pr.yml`.
