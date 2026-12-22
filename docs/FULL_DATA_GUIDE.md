# Complete cleaned data — use the original folder directly

**No samples. No ZIP extraction. No copying hundreds of megabytes.** You already have the original `Project/data_clean` directory on your Windows computer. Keep it where it is.

Recommended layout:

```text
Project/
├── data_clean/
│   ├── dataset_summary.csv
│   ├── labels_quarterly.csv
│   ├── labels_quarterly_all_states.csv
│   ├── panel_sample_tickers.csv
│   ├── panel_tickers.csv
│   ├── sec_quarterly_wide.csv
│   ├── tabular_labeled.csv
│   ├── text_labeled.parquet
│   ├── transcripts_quarterly.parquet
│   ├── warn_matched_notices.csv
│   ├── warn_name_matches.csv
│   └── warn_notices_clean.csv
└── layoff-risk-prediction/
```

The full portfolio's financial baseline and Task 4 notebook require these three datasets:

| File | What it contains |
|---|---|
| `tabular_labeled.csv` | All cleaned financial company-quarter rows, labels and engineered features |
| `text_labeled.parquet` | All labeled earnings-call transcripts |
| `labels_quarterly.csv` | Company-quarter WARN targets |

The extra original files support the broader preprocessing pipeline. Keep all twelve in `data_clean` for archival completeness; the *financial baseline* only reads tabular CSV, and *Task 4* reads these three files.

## Windows quick start

Open PowerShell in `Project/layoff-risk-prediction/`:

```powershell
python -m pip install -r requirements.txt
python scripts/check_cleaned_data.py
python scripts/train_financial_baseline.py
```

This auto-detects the original `Project/data_clean/` folder and reads all original rows; **it never creates or uses `sample` data**.

If the repository is not next to `data_clean`, specify the full Windows path in PowerShell:

```powershell
python scripts/check_cleaned_data.py --data-dir "C:\Users\YOUR_NAME\OneDrive\Master MSIS\Deep Learning\Project\data_clean"
python scripts/train_financial_baseline.py --data-dir "C:\Users\YOUR_NAME\OneDrive\Master MSIS\Deep Learning\Project\data_clean"
```

The path above is an EXAMPLE. Use your own actual OneDrive path. Alternatively, set `LAYOFF_DATA_DIR` to that folder before launching Jupyter so Task 4 can find it.

## Research notebooks

- `notebooks/02_text_cnn_bilstm_task4.ipynb` now auto-detects the existing cleaned data locally or via `LAYOFF_DATA_DIR` (a full text training run can take substantial compute).
- `notebooks/01_full_team_project_recovered.ipynb` preserves the original team's comprehensive pipeline and Colab paths. To rerun all original cells, other raw data and setup may still be necessary.

## GitHub publishing

The GitHub repository includes **code + docs + real original figures, but no large datasets**. That distinction is deliberate: your local project uses full cleaned data, while the public repo does not redistribute third-party transcripts or huge Parquet files. Keep `data_clean` as a sibling of the repository (outside Git tracking), or place it inside the repository only if you retain the `.gitignore` rule `data_clean/`.

If you eventually need to distribute datasets, confirm rights with the team and upstream publishers first. Git LFS can technically hold large files but does not solve licensing issues or storage quotas.
