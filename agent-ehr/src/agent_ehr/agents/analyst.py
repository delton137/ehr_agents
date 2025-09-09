import pandas as pd
from google.cloud import bigquery
from ..tools.stats import fit_logistic, compute_covariate_balance
from ..tools.report import render_report

def analyze_and_report(client: bigquery.Client, matrix_table: str, study_card: dict) -> dict:
    df = client.query(f"SELECT * FROM `{matrix_table}`").to_dataframe()
    covars = [c for c in df.columns if c not in ("person_id","exposure_flag","outcome_flag")]
    results = fit_logistic(df, covars=covars)
    balance = compute_covariate_balance(df, "exposure_flag", [c for c in covars if df[c].nunique()==2])
    report_path = render_report(study_card, results, balance, out_path="data/runs/report.md")
    return {"results": results, "balance": balance, "report_path": report_path}
