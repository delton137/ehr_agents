from pydantic import BaseModel
from typing import Dict

class Manifest(BaseModel):
    study_id: str
    study_card_sha256: str
    concept_sets_sha256: Dict[str,str]
    sql_sha256: Dict[str,str]
    ts_start: str
    ts_end: str
    env: Dict[str,str]
