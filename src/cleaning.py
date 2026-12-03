"""Reusable cleaning functions for the CRM Sales Opportunities project.

Each function returns a new object (nothing is modified in place):
the notebook keeps the result by assigning it.
"""

from pathlib import Path

import pandas as pd


def clean_text_columns(df):
    """Return a copy of df without leading/trailing spaces in text columns."""
    df = df.copy()
    for col in df.columns:
        if pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].str.strip()
    return df


def remove_duplicates(df, key):
    """Return df with one row per key (first copy kept) and a fresh index."""
    return df.drop_duplicates(subset=key).reset_index(drop=True)


def count_unmatched(df, column, reference, reference_column):
    """Count the filled values of df[column] absent from reference[reference_column]."""
    values = df[column].dropna()
    return int((~values.isin(reference[reference_column])).sum())


def parse_dates(df, columns, date_format="%Y-%m-%d"):
    """Return a copy of df with columns read as dates in one explicit format.

    Raises a ValueError if a value does not match the format
    (it would silently become NaT otherwise).
    """
    df = df.copy()
    for col in columns:
        parsed = pd.to_datetime(df[col], format=date_format, errors="coerce")
        n_new_nat = int(parsed.isna().sum() - df[col].isna().sum())
        if n_new_nat:
            raise ValueError(f"{col}: {n_new_nat} dates do not match {date_format}")
        df[col] = parsed
    return df


def iqr_outlier_mask(series, k=1.5):
    """Return True for values outside [Q1 - k * IQR, Q3 + k * IQR]."""
    q1, q3 = series.quantile([0.25, 0.75])
    iqr = q3 - q1
    return (series < q1 - k * iqr) | (series > q3 + k * iqr)


def save_tables(tables, folder):
    """Save each DataFrame of the dict as <name>_clean.csv (folder created if needed)."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for name, df in tables.items():
        df.to_csv(folder / f"{name}_clean.csv", index=False)


def missing_report(tables):
    """Count missing values and percentages for each table and column."""
    return pd.concat({name: pd.DataFrame({
        'Missing': df.isna().sum(), 'Missing (%)': df.isna().mean() * 100
    }) for name, df in tables.items()}, names=['Table', 'Column']).round(2)


def duplicate_report(tables, keys):
    """Compare exact duplicates and repeated business keys."""
    return pd.DataFrame([{'Table': name, 'Exact duplicates': df.duplicated().sum(),
                          'Repeated keys': df.duplicated(subset=keys[name]).sum(),
                          'Missing keys': df[keys[name]].isna().sum().sum()}
                         for name, df in tables.items()]).set_index('Table')


def normalize_labels(series, replacements=None, case=None):
    """Strip labels, optionally normalize case and correct known spellings."""
    result = series.str.strip()
    if case == 'lower':
        result = result.str.lower()
    elif case == 'title':
        result = result.str.title()
    return result.replace(replacements or {})


def quality_summary(before, after):
    """Compare row counts, exact duplicates and missing cells."""
    return pd.DataFrame([{'Table': name, 'Rows before': len(df),
        'Rows after': len(after[name]), 'Rows removed': len(df)-len(after[name]),
        'Duplicates before': df.duplicated().sum(),
        'Duplicates after': after[name].duplicated().sum(),
        'Missing before': df.isna().sum().sum(),
        'Missing after': after[name].isna().sum().sum()}
        for name, df in before.items()]).set_index('Table')


def key_is_valid(df, columns):
    """Check that business keys are filled, nonblank and unique."""
    values = df[columns]
    return bool(values.notna().all().all() and
                all(values[col].astype('string').str.strip().ne('').fillna(False).all()
                    for col in columns) and
                not df.duplicated(subset=columns).any())


def numeric_quality_report(tables, rules):
    """Report invalid and missing numeric values without modifying the data."""
    rows = []
    for name, columns in rules.items():
        for col, rule in columns.items():
            original = tables[name][col]
            numeric = pd.to_numeric(original, errors='coerce')
            valid = numeric.notna() & ~numeric.isin([float('inf'), float('-inf')])
            valid = valid & (numeric >= rule['min'])
            if 'max' in rule:
                valid = valid & (numeric <= rule['max'])
            if rule.get('integer', False):
                valid = valid & (numeric % 1 == 0)
            invalid = original.notna() & ~valid.fillna(False)
            missing = int(original.isna().sum())
            rows.append({'Table': name, 'Column': col, 'Invalid': int(invalid.sum()),
                         'Missing': missing, 'Required': rule.get('required', True)})
    return pd.DataFrame(rows)
