<p align="center"><img src="assets/banner.svg" alt="CSV Lens" width="100%"></p>

# CSV Lens

> Profile any CSV for schema drift, missing values, outliers, duplicates, and possible PII.

[![CI](https://github.com/zchstime/csv-lens/actions/workflows/ci.yml/badge.svg)](https://github.com/zchstime/csv-lens/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB)](pyproject.toml)
[![Zero dependencies](https://img.shields.io/badge/runtime_dependencies-0-16a34a)](pyproject.toml)
[![MIT](https://img.shields.io/badge/license-MIT-f59e0b)](LICENSE)

CSV Lens is a focused, privacy-friendly command-line tool that solves one recurring problem without an account, API key, or opaque cloud workflow. The core is intentionally small enough to audit and useful enough to run immediately.

## Why this exists

Profile any CSV for schema drift, missing values, outliers, duplicates, and possible PII. Most tools in this category either upload sensitive inputs or hide simple logic behind a subscription. This project keeps the workflow local, the output portable, and every decision explainable.

## Highlights

- Automatic column type inference
- Missing and duplicate row analysis
- Robust numeric outlier detection
- Email and phone risk hints
- Shareable Markdown data-quality report
- Python standard library only at runtime

## Quick start

```bash
git clone https://github.com/zchstime/csv-lens.git
cd csv-lens
python -m pip install -e .

csv-lens examples/people.csv --output profile.md
```

Try the safe synthetic data under [`examples/`](examples/) or run `csv-lens --help` for every option.

## How it works

```text
local input → deterministic analysis → evidence-rich report → portable output
```

The default path performs no network requests. Rules live in ordinary Python and reports point back to the evidence that triggered them, making the tool easy to understand, fork, and improve.

Date inference uses all nonblank cells in a column. For example, `2024-02-29`
is a `date`, while `2024-02-29T12:30:45Z` is a `datetime`. A column mixing
both stays `text`. Compact numeric values such as `20240229` remain integers.

## Who it is for

- People who want a useful result in under a minute
- Developers adding a lightweight quality gate to CI
- Privacy-conscious users who prefer inspectable local tools
- Contributors looking for a compact, approachable Python project

## Test

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

CI tests Python 3.11, 3.12, and 3.13. The repository includes synthetic fixtures so contributors can reproduce behavior without private data.

## Privacy and limitations

Inputs stay on your machine in the default workflow. Generated reports can still contain excerpts from source files, so review them before sharing. Heuristics favor transparent, conservative results over pretending to be infallible.

## Roadmap

- More import and export formats
- A documented rule/plugin interface
- Optional local-model enrichment behind an explicit flag
- Community fixtures for additional real-world edge cases

Have an idea that would make this part of your daily workflow? Open a feature request. If the project saves you time, **star it so you can find it again**.

## Community

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a change. By participating, you agree to [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Security issues belong in the private process described by [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 zchstime
