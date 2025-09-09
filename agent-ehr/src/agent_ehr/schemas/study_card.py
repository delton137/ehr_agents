from pydantic import BaseModel, Field
from typing import Literal, List, Optional, Dict, Any

Design = Literal["case_control", "cross_sectional", "new_user_cohort"]

class Temporal(BaseModel):
    after_exposure_days: int = 0
    lookback_days: int = 365
    followup_min_days: Optional[int] = None

class EntitySpec(BaseModel):
    type: Literal["condition", "drug", "measurement"]
    name: str
    concept_set_ref: Optional[str] = None
    min_occurrences: int = 1
    temporal: Optional[Temporal] = None
    unit_rule: Optional[str] = None   # for labs

class Population(BaseModel):
    min_age: int = 18
    sex: Optional[Literal["F", "M"]] = None

class Analysis(BaseModel):
    model: Literal["logistic", "cox"] = "logistic"
    ps_method: Optional[Literal["none","logit_l2","gbm"]] = "logit_l2"
    site_effects: Optional[Literal["none","fixed","random"]] = "fixed"

class Privacy(BaseModel):
    min_cell_size: int = 20

class StudyCard(BaseModel):
    id: str
    objective: str
    design: Design
    population: Population
    exposure: EntitySpec
    outcome: EntitySpec
    covariates: Dict[str, List[str]] = Field(default_factory=dict)
    analysis: Analysis = Analysis()
    sensitivity: List[Dict[str, Any]] = Field(default_factory=list)
    privacy: Privacy = Privacy()
