#!/usr/bin/env python3
"""Train a reproducible *baseline* on ALL original cleaned financial data.

This uses the real complete tabular_labeled.csv (no sample or synthetic data).
It is not the exact tuned 58-feature Random Forest from the research notebook.
"""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import roc_auc_score, precision_score, recall_score, f1_score, confusion_matrix

from data_paths import locate_data_clean
SHARED_FEATURES = [
    'f_revenue', 'f_rev_growth_qoq', 'f_rev_growth_yoy', 'f_op_margin', 'f_op_margin_chg',
    'NetIncomeLoss', 'OperatingIncomeLoss', 'IncomeTaxExpenseBenefit', 'EarningsPerShareDiluted',
    'ComprehensiveIncomeNetOfTax', 'f_sga_ratio', 'f_sga_ratio_chg', 'f_restructuring_flag',
    'SellingGeneralAndAdministrativeExpense', 'InterestExpense', 'f_cash_assets', 'Assets',
    'AssetsCurrent', 'CashAndCashEquivalentsAtCarryingValue', 'AccountsReceivableNetCurrent',
    'InventoryNet', 'Goodwill', 'PropertyPlantAndEquipmentNet', 'OtherAssetsNoncurrent',
    'IntangibleAssetsNetExcludingGoodwill', 'Liabilities', 'LiabilitiesCurrent', 'StockholdersEquity',
    'RetainedEarningsAccumulatedDeficit', 'AccountsPayableCurrent', 'LongTermDebtNoncurrent',
    'OtherLiabilitiesNoncurrent', 'OperatingLeaseLiabilityNoncurrent',
    'AccumulatedOtherComprehensiveIncomeLossNetOfTax', 'OperatingLeaseRightOfUseAsset',
    'WeightedAverageNumberOfDilutedSharesOutstanding'
]

TARGET = 'y_next'


def lag_by_company(df, feature_names):
    """Predict next-quarter notices using previous-quarter financial records.

    Don't silently use a non-adjacent earlier quarter when the prior quarter is absent.
    """
    df = df.sort_values(['ticker', 'quarter']).copy()
    current = pd.PeriodIndex(df['quarter'], freq='Q')
    preceding = df.groupby('ticker')['quarter'].shift(1)
    valid = preceding.notna()
    preceding_period = pd.PeriodIndex(preceding[valid], freq='Q')
    consecutive = pd.Series(False, index=df.index)
    consecutive.loc[valid] = (current[valid.to_numpy()].asi8 - preceding_period.asi8) == 1
    delayed = df.groupby('ticker')[feature_names].shift(1)
    delayed.loc[~consecutive] = np.nan
    for col in feature_names:
        df[col] = delayed[col].astype('float64')
    return df, consecutive


def main():
    parser = argparse.ArgumentParser(description='Train a 36-feature baseline on the complete original cleaned financial dataset.')
    parser.add_argument('--data-dir', type=Path, help='Existing data_clean folder. Normally detected automatically.')
    args = parser.parse_args()
    path = locate_data_clean(args.data_dir) / 'tabular_labeled.csv'
    if not path.is_file():
        parser.error(f'Data file not found: {path}. See docs/FULL_DATA_GUIDE.md')
    # Read only 39 columns from the original 2,760-column cleaned CSV; this keeps memory manageable.
    keep_cols = set(SHARED_FEATURES) | {'ticker', 'quarter', TARGET}
    df = pd.read_csv(path, usecols=lambda col: col in keep_cols)
    missing = sorted(keep_cols - set(df.columns))
    if missing:
        raise ValueError(f'Missing required columns in {path.name}: {missing}')
    feature_names = SHARED_FEATURES
    print('Input:', path, '| Raw rows:', len(df))
    df, consecutive = lag_by_company(df, feature_names)
    df = df.loc[consecutive & df[TARGET].notna()].copy()
    train = df[df.quarter.le('2022Q4')]
    val = df[df.quarter.between('2023Q1', '2023Q4')]
    test = df[df.quarter.between('2024Q1', '2025Q4')]
    assert all(len(x) > 20 for x in (train, val, test)), 'Too few rows after lagging.'
    imputer = SimpleImputer(strategy='median', keep_empty_features=True)
    x_train = imputer.fit_transform(train[feature_names])
    x_val = imputer.transform(val[feature_names])
    x_test = imputer.transform(test[feature_names])
    model = RandomForestClassifier(
        n_estimators=200, max_depth=10, min_samples_leaf=15,
        class_weight='balanced_subsample', random_state=42, n_jobs=-1)
    model.fit(x_train, train[TARGET].astype(int))
    v = model.predict_proba(x_val)[:,1]
    t = model.predict_proba(x_test)[:,1]
    print('FULL CLEANED DATA / 36-FEATURE BASELINE: these results are NOT the published tuned 58-feature team model metrics.')
    print('Train / Validation / Test:', len(train),len(val),len(test))
    print('Validation ROC-AUC:', round(roc_auc_score(val[TARGET],v),4))
    p=(t>=0.5).astype(int)
    print('Test ROC-AUC:     ', round(roc_auc_score(test[TARGET],t),4))
    print('Precision @ 0.5: ', round(precision_score(test[TARGET],p,zero_division=0),4))
    print('Recall @ 0.5:    ', round(recall_score(test[TARGET],p,zero_division=0),4))
    print('F1 @ 0.5:        ', round(f1_score(test[TARGET],p,zero_division=0),4))
    print('Confusion matrix:\n', confusion_matrix(test[TARGET],p))

if __name__=='__main__': main()
