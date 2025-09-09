import re
from typing import Optional, Dict, Any
from ..schemas.study_card import StudyCard
from ..tools.pdf import extract_text_from_pdf

def plan_study(spec: dict) -> dict:
    """Validate and return the study card as a dict (schema guardrail)."""
    card = StudyCard.model_validate(spec)
    return card.model_dump()

def parse_study_from_pdf(pdf_path: str, overrides: Optional[Dict[str, Any]] = None) -> dict:
    """Heuristically parse a PDF paper into a StudyCard dict; apply overrides.

    This is a minimal first pass: it pulls text, searches for common exposure/outcome
    terms in title/abstract, and constructs a case_control design. Users should
    review/override fields as needed.
    """
    text = extract_text_from_pdf(pdf_path)
    head = text[:5000]
    title_match = re.search(r"^\s*(.+?)\n", head)
    title = title_match.group(1).strip() if title_match else "Study"

    # crude exposure/outcome guesses from keywords
    # users should supply explicit overrides for correctness
    exp = None
    out = None
    for kw in ["gabapentin","metformin","statin","aspirin","hidradenitis suppurativa","psoriasis","dysphonia","vitamin d","alopecia","pcos","dysphagia","alzheimer"]:
        if re.search(rf"\b{re.escape(kw)}\b", head, flags=re.IGNORECASE):
            if exp is None:
                exp = kw
            else:
                out = kw
                break

    # defaults if not found
    exp = exp or "exposure_term"
    out = out or "outcome_term"

    candidate = {
        "id": re.sub(r"[^a-z0-9_]+","_", title.lower())[:40] or "study_from_pdf",
        "objective": title,
        "design": "case_control",
        "population": {"min_age": 18},
        "exposure": {"type":"condition","name": exp, "min_occurrences": 1},
        "outcome": {"type":"condition","name": out},
        "covariates": {"demographics":["sex"]},
        "analysis": {"model":"logistic","ps_method":"logit_l2","site_effects":"fixed"},
        "privacy": {"min_cell_size": 20}
    }
    if overrides:
        # shallow merge of overrides
        for k,v in overrides.items():
            if isinstance(v, dict) and isinstance(candidate.get(k), dict):
                candidate[k].update(v)
            else:
                candidate[k] = v
    # validate
    return StudyCard.model_validate(candidate).model_dump()
