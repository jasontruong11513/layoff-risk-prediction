# Predicting Layoff Risk from Financial Reports & Earnings Calls

*A collaborative machine-learning / deep-learning project curated as a portfolio repository. My assigned focus: PyTorch Text CNN and bidirectional LSTM.*

![Test AUC and F1 across the team models](figures/all_models_test_auc_f1.png)

## The problem

Can publicly available financial reports and earnings-call transcripts help estimate whether a large US company will file a WARN layoff notice next quarter? Our study covers **549 large US companies, 2017–2025**, combining SEC financial statements, earnings-call text, and WARN notices. We split by time: **training 2017–2022**, **validation 2023**, **test 2024–2025**. Features were lagged to avoid using disclosures that were not yet available.

## Results from the original team study

| Input | Model | Test ROC-AUC |
|---|---|---:|
| Financial statements | **Random Forest** | **0.791** |
| Financial statements | Feedforward network | 0.765 |
| Financial statements | LSTM | 0.764 |
| Earnings-call text | Random Forest (TF-IDF + keywords) | 0.720 |
| Earnings-call text | **Bidirectional LSTM** | **0.730** |
| Earnings-call text | Text CNN | 0.695 |

The CNN reported **94.3% test accuracy but 0 WARN recall** at a 0.5 threshold; this reflects strong class imbalance and illustrates why recall, precision and ROC-AUC must be considered together. The text neural networks had **2,348** test calls, versus **2,884** for text classic models; the AUC comparison is descriptive rather than an identical-row head-to-head comparison. The BiLSTM trained in roughly **883 seconds** versus **5.5 seconds** for the text Random Forest in the original experiments. Training environments differed, so this is not a controlled hardware benchmark.

Combining text and financial information gave **+0.006 test AUC** over financial information alone on a shared subset; the uncertainty interval contained zero.

![Test ROC curves, Text CNN vs BiLSTM](figures/text_cnn_bilstm_test_roc.png)

## My contribution — Jason Truong

I worked on **Task 4: unstructured-text deep learning**, including transcript tokenization/input design, Text CNN/BiLSTM implementation, two-stage hyperparameter comparison, ROC-AUC/precision/recall/F1 evaluation, and training-cost / overfitting analysis. Other teammates led data gathering, data cleaning, financial and classic-text models, final comparative evaluation, and deployment. This is **team research**, not an exclusively individual project.

**Team:** Samin Kalbasi, Alexa Miao, Hetvi Shah, Jason Truong, Payel Sarkar. IS 675, CSULB (2026).

## Repository layout

```text
layoff-risk-prediction/
├── README.md
├── notebooks/
│   ├── 01_full_team_project_recovered.ipynb
│   └── 02_text_cnn_bilstm_task4.ipynb
├── scripts/
│   ├── data_paths.py
│   ├── check_cleaned_data.py
│   └── train_financial_baseline.py
├── figures/                    # 19 plots from the original notebook
├── docs/                       # results, data guide, attribution, publishing notes
├── requirements.txt
├── requirements-full.txt
└── .gitignore
```

**No sample dataset is used or bundled.** The scripts use the complete original cleaned data stored on your own computer. The dataset is deliberately not included in the public GitHub repository (large transcript files and distribution rights).

## Use the full original cleaned data already on your computer

The recommended local layout matches the original `Project/data_clean` folder:

```text
Project/
├── data_clean/                     # Your EXISTING full cleaned datasets; leave untouched
│   ├── tabular_labeled.csv
│   ├── text_labeled.parquet
│   ├── labels_quarterly.csv
│   ├── transcripts_quarterly.parquet
│   ├── sec_quarterly_wide.csv
│   └── ...                         # The other original cleaned data files
└── layoff-risk-prediction/         # This GitHub repository
    ├── README.md
    ├── notebooks/
    └── scripts/
```

Run in `layoff-risk-prediction`:

```powershell
python -m pip install -r requirements.txt
python scripts/check_cleaned_data.py
python scripts/train_financial_baseline.py
```

The scripts **automatically locate the sibling `../data_clean/` directory** and use the **full `tabular_labeled.csv`**. Nothing needs to be zipped, extracted, duplicated, or uploaded to run them. If the data folder is elsewhere:

```powershell
python scripts/check_cleaned_data.py --data-dir "D:\my-folder\data_clean"
python scripts/train_financial_baseline.py --data-dir "D:\my-folder\data_clean"
```

The standalone financial baseline reads all original financial rows, but uses only **36 selected features** and a simpler fixed Random Forest. Its newly computed metrics are **not** the original team's tuned **58-feature** 0.791 ROC-AUC result.

### Running the Task 4 notebook

Install the research dependencies (`pip install -r requirements-full.txt`) and open `notebooks/02_text_cnn_bilstm_task4.ipynb` with Jupyter. Its setup cell auto-discovers `data_clean` in the local directory hierarchy; in a different location, set the environment variable `LAYOFF_DATA_DIR` before launching Jupyter. The notebook expects full transcript data and performs potentially expensive CNN/BiLSTM training. Saved checkpoints/metrics from the original study are **not part of this repository**.

The team-wide notebook is a **cell-by-cell recovery from its executed HTML export**. It includes the historical data-generation pipeline, which additionally requires the team's raw inputs, Google Colab layout, and saved intermediate results. The existence of the cleaned data does not make *every* historical preprocessing cell turnkey reproducible. See [recovery notes](docs/RECOVERY_NOTES.md).

## Figures and documentation

- [Text CNN vs BiLSTM ROC curves](figures/text_cnn_bilstm_test_roc.png)
- [All models, ROC-AUC and F1](figures/all_models_test_auc_f1.png)
- [AUC versus runtime](figures/auc_vs_training_time.png)
- [Financial + text ROC curves](figures/combined_financial_text_roc.png)
- [Amazon case study](figures/amazon_risk_score_timeline.png)
- [How to use the full local data](docs/FULL_DATA_GUIDE.md)
- [Data sources](docs/DATA_SOURCES.md)
- [Publishing checklist](docs/PUBLICATION_CHECKLIST.md)

## Data rights and responsible use

Sources: [SEC EDGAR](https://www.sec.gov/about/developer-resources), [earnings-call transcripts](https://huggingface.co/datasets/kurry/sp500_earnings_transcripts), and [WARN filings](https://github.com/kadoa-org/layoffs-tracker). Full third-party transcripts and team data are not redistributed here. Check source terms and obtain team agreement before publishing collaborative code. Do not infer layoffs for individual employees from a company-level score, and remember WARN notices incompletely capture layoffs.

No claim is made that the simplified baseline exactly reproduces the full-study metrics or that the team-wide historical notebook is fully runnable from cleaned data alone.
