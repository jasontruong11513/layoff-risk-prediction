# Notebook recovery notes

The full notebook in `notebooks/01_full_team_project_recovered.ipynb` was reconstructed from the user-provided `IS675_Team3_Final_Project_Code.html` notebook export, not authored from scratch. The code cell text and order come directly from the HTML, while the Markdown is converted back from the rendered HTML (wording may differ in formatting). Outputs including embedded plots and tables were preserved where possible.

This is a recovered research artifact, **not** an independently re-executed or fully environment-reproducible notebook. The original pipeline expects raw data in a Google Drive folder (`/content/drive/MyDrive/IS675_Layoff_Project/data_raw`), dependencies and saved intermediate artifacts. Raw data and saved checkpoints are not included here.

For an independently runnable 36-feature Random Forest baseline on the **complete original cleaned financial dataset**, run `python scripts/train_financial_baseline.py` next to your existing `data_clean` folder. This simplified baseline is not identical to the tuned 58-feature model used in the full study.
