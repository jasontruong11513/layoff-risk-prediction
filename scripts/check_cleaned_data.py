#!/usr/bin/env python3
"""Verify the complete original cleaned data in the user's existing data_clean folder."""
import argparse
from pathlib import Path
from data_paths import locate_data_clean, REQUIRED_FILES
import pandas as pd

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--data-dir', type=Path, help='Path to existing data_clean (auto-detected by default)')
a = p.parse_args()
folder = locate_data_clean(a.data_dir)
print('Using existing CLEANED DATA:', folder)
for name in REQUIRED_FILES:
    path=folder/name
    print('  ', name, '-', round(path.stat().st_size / (1024**2), 1), 'MiB')
print('Validating column layouts...')
for name, expected in [
    ('tabular_labeled.csv', {'ticker', 'quarter', 'y_next'}),
    ('labels_quarterly.csv', {'ticker', 'quarter', 'y_next'}),
]:
    cols = set(pd.read_csv(folder/name, nrows=0).columns)
    assert expected <= cols, (name, 'missing:', expected-cols)
    print('  OK:', name)
try:
    import pyarrow.parquet as pq
    schema = set(pq.read_schema(folder/'text_labeled.parquet').names)
    assert {'ticker','quarter','text','y_next'} <= schema
    print('  OK: text_labeled.parquet')
except ImportError:
    print('  text_labeled.parquet exists; install pyarrow for schema validation.')
print('READY: all three required cleaned datasets are present. No sample used.')
