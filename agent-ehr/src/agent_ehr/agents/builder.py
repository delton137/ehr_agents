import json, pathlib
from jinja2 import Environment, FileSystemLoader
from google.cloud import bigquery

def _render_sql(template_name: str, params: dict) -> str:
    env = Environment(loader=FileSystemLoader("src/agent_ehr/templates/sql"))
    tmpl = env.get_template(template_name)
    return tmpl.render(**params)

def build_analysis_matrix(client: bigquery.Client, study_card: dict, concept_refs: dict, project: str, dataset: str) -> str:
    exp_cs = json.loads(pathlib.Path(concept_refs["exposure_ref"]).read_text())
    out_cs = json.loads(pathlib.Path(concept_refs["outcome_ref"]).read_text())
    lookback = 365
    if study_card.get("exposure", {}).get("temporal"):
        lookback = study_card["exposure"]["temporal"].get("lookback_days", 365)

    sql = _render_sql("case_control.sql.j2", {
        "project": project,
        "dataset": dataset,
        "min_occurrences": study_card["exposure"].get("min_occurrences", 1),
        "min_age": study_card["population"].get("min_age", 18),
        "lookback_days": lookback
    })

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ArrayQueryParameter("exposure_concepts","INT64",exp_cs["standard_concept_ids"]),
            bigquery.ArrayQueryParameter("outcome_concepts","INT64",out_cs["standard_concept_ids"]),
        ]
    )

    # Materialize as table in <dataset>_scratch
    scratch = f"{dataset}_scratch"
    table_id = f"{project}.{scratch}.{study_card['id']}_matrix"
    client.query(f"CREATE SCHEMA IF NOT EXISTS `{project}.{scratch}`").result()
    client.query(f"""CREATE OR REPLACE TABLE `{table_id}` AS
{sql}
""" , job_config=job_config).result()

    return table_id
