from agent_ehr.schemas.study_card import StudyCard

def test_study_card_validates():
    StudyCard.model_validate({
        "id":"hs_pcos_v1",
        "objective":"Association between HS and PCOS",
        "design":"case_control",
        "population":{"min_age":18},
        "exposure":{"type":"condition","name":"hidradenitis suppurativa","min_occurrences":2},
        "outcome":{"type":"condition","name":"polycystic ovary syndrome"},
        "covariates":{"demographics":["sex"]}
    })
