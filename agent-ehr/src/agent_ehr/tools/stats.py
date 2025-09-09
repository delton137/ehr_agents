import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from lifelines import CoxPHFitter

def smd_binary(x: pd.Series, t: pd.Series) -> float:
    p1, p0 = x[t==1].mean(), x[t==0].mean()
    p = (p1*(t==1).mean() + p0*(t==0).mean())
    return float((p1 - p0)/np.sqrt(p*(1-p)+1e-9))

def fit_logistic(df: pd.DataFrame, y_col: str="outcome_flag", t_col: str="exposure_flag", covars=None):
    covars = covars or []
    X = df[[t_col] + covars].astype(float).values
    y = df[y_col].astype(int).values
    lr = LogisticRegression(max_iter=2000, solver="lbfgs").fit(X, y)
    # Approximate SE via (X'X)^-1 diagonal (naive)
    XtX_inv = np.linalg.pinv(X.T @ X + 1e-6*np.eye(X.shape[1]))
    beta = float(lr.coef_[0][0])
    se = float(np.sqrt(XtX_inv[0,0]))
    or_ = float(np.exp(beta))
    ci = (float(np.exp(beta-1.96*se)), float(np.exp(beta+1.96*se)))
    return {"OR": or_, "CI95": ci}

def compute_covariate_balance(df: pd.DataFrame, t_col: str, covars):
    balance = {}
    for c in covars:
        if df[c].nunique() == 2:
            balance[c] = smd_binary(df[c].astype(float), df[t_col])
    return balance
