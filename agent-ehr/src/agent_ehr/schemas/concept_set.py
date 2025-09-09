from pydantic import BaseModel
from typing import List

class ConceptSet(BaseModel):
    name: str
    domain: str                  # "condition" | "drug" | "measurement"
    standard_concept_ids: List[int]
    excluded_concept_ids: List[int] = []
    include_descendants: bool = True
    athena_version: str
    created: str                 # ISO timestamp
