# Data sources and access

The original research used three public data collections: (1) U.S. SEC EDGAR XBRL financial statements, (2) kurry S&P 500 earnings-call transcripts hosted on Hugging Face, and (3) Kadoa U.S. WARN notice records. See the source URLs in the [main README](../README.md).

The user-provided original archive contained about 1.06 GB of uncompressed cleaned data, including large transcript and labeled-text Parquet files. These files have **not** been committed to the portfolio repository. The enclosed `the full original local data_clean folder` comes from the cleaned financial panel using a fixed seed and preserves all available quarters for selected tickers.

This repository intentionally does not include full transcripts or the raw/cleaned full datasets. SEC financial facts and WARN records may be available publicly, but redistribution and specific licensing of third-party transcript datasets must be verified with the source owners.

Original full-project path convention in Google Colab: `/content/drive/MyDrive/IS675_Layoff_Project/`, with `data_raw/`, `data_clean/`, `charts/`, and `results/` subfolders.

Most performance numbers in the README are taken from the original executed team's notebook and final report; they were **not independently rerun** during creation of this portfolio copy.
