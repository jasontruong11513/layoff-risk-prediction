"""Find an existing full cleaned dataset, normally Project/data_clean.

No data are bundled or downloaded; the repository uses existing local files.
"""
import os
from pathlib import Path

REQUIRED_FILES = ('tabular_labeled.csv','text_labeled.parquet','labels_quarterly.csv')
ROOT = Path(__file__).resolve().parents[1]


def locate_data_clean(explicit=None):
    candidates = []
    if explicit:
        candidates.append(Path(explicit).expanduser())
    if os.getenv('LAYOFF_DATA_DIR'):
        candidates.append(Path(os.environ['LAYOFF_DATA_DIR']).expanduser())
    candidates += [
        ROOT.parent / 'data_clean',  # recommended: Project/data_clean, Project/layoff-risk-prediction
        ROOT / 'data_clean',         # alternative: repo/data_clean (gitignored)
        ROOT.parent / 'Cleaned Datasets',
        ROOT / 'Cleaned Datasets',
        Path('/content/drive/MyDrive/IS675_Layoff_Project/Cleaned Datasets'),
        Path('/content/gdrive/MyDrive/IS675_Layoff_Project/Cleaned Datasets'),
    ]
    seen = set()
    for candidate in candidates:
        candidate = candidate.resolve()
        if candidate in seen:
            continue
        seen.add(candidate)
        if all((candidate / f).is_file() for f in REQUIRED_FILES):
            return candidate
    checks = '\n'.join('  - '+str(p) for p in candidates)
    raise FileNotFoundError(
        'Cannot find the three original cleaned dataset files. Checked:\n' + checks +
        '\nSpecify --data-dir "C:/.../Project/data_clean" or set LAYOFF_DATA_DIR.'
    )
