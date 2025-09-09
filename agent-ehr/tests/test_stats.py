import pandas as pd
from agent_ehr.tools.stats import fit_logistic

def test_fit_logistic_runs():
    df = pd.DataFrame({
        "outcome_flag":[0,1,0,1,0,1,0,1],
        "exposure_flag":[0,1,0,1,0,1,0,1],
        "sex":[0,1,0,1,0,1,0,1]
    })
    res = fit_logistic(df, covars=["sex"])
    assert "OR" in res and "CI95" in res
