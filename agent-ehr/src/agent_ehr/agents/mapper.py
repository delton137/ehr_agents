import json, pathlib
from google.cloud import bigquery
from ..tools.omop import build_concept_set
from ..schemas.concept_set import ConceptSet

def map_concepts(study_card: dict, client: bigquery.Client, project: str, dataset: str) -> dict:
    exp_name = study_card["exposure"]["name"]
    out_name = study_card["outcome"]["name"]
    exp_cs = ConceptSet.model_validate(build_concept_set(client, project, dataset, exp_name, [exp_name], study_card["exposure"]["type"]))
    out_cs = ConceptSet.model_validate(build_concept_set(client, project, dataset, out_name, [out_name], study_card["outcome"]["type"]))
    out_dir = pathlib.Path("data/conceptsets"); out_dir.mkdir(parents=True, exist_ok=True)
    exp_path = out_dir / f"{exp_cs.name}.json"
    out_path = out_dir / f"{out_cs.name}.json"
    exp_path.write_text(exp_cs.model_dump_json(indent=2))
    out_path.write_text(out_cs.model_dump_json(indent=2))
    return {"exposure_ref": str(exp_path), "outcome_ref": str(out_path)}
