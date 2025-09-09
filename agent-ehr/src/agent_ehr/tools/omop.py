from google.cloud import bigquery
from typing import List, Dict

def _descendants_sql(project: str, dataset: str, concept_ids: List[int]) -> str:
    ids = ",".join(map(str, concept_ids)) or "-1"
    return f"""
    SELECT DISTINCT ca.descendant_concept_id AS concept_id
    FROM `{project}.{dataset}.concept_ancestor` ca
    WHERE ca.ancestor_concept_id IN ({ids})
    """

def search_standard_concepts(client: bigquery.Client, project: str, dataset: str, names: List[str], domain: str) -> List[int]:
    q = f"""
    SELECT concept_id
    FROM `{project}.{dataset}.concept`
    WHERE LOWER(concept_name) IN UNNEST(@names)
      AND domain_id = @domain AND standard_concept = 'S'
    """
    job = client.query(q, job_config=bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ArrayQueryParameter("names","STRING",[n.lower() for n in names]),
            bigquery.ScalarQueryParameter("domain","STRING",domain.upper())
        ]))
    return [r["concept_id"] for r in job.result()]

def build_concept_set(client: bigquery.Client, project: str, dataset: str, name: str, seeds: List[str], domain: str) -> Dict:
    seed_ids = search_standard_concepts(client, project, dataset, seeds, domain)
    desc_sql = _descendants_sql(project, dataset, seed_ids)
    desc = [r["concept_id"] for r in client.query(desc_sql).result()]
    concept_ids = sorted(set(seed_ids + desc))
    return {
      "name": f"{name.replace(' ','_').lower()}_v1",
      "domain": domain,
      "standard_concept_ids": concept_ids,
      "include_descendants": True,
      "athena_version": "2025-08",
      "created": "2025-09-09T00:00:00Z"
    }
