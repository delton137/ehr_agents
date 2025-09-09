import pandas as pd

def assert_min_cell(df: pd.DataFrame, cols, k: int=20):
    counts = df.groupby(cols).size()
    if (counts < k).any():
        raise RuntimeError(f"Cell size < {k} detected; abort.")
