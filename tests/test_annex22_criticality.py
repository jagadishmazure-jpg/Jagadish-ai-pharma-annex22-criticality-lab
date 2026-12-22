import pytest
from annex22_criticality import *
def test_static_deterministic_critical_allowed_with_controls():
    d=classify_application("static_deterministic",["product_quality"]); assert d.allowed and d.critical and "controlled change" in d.conditions
@pytest.mark.parametrize("mt",["dynamic_learning","probabilistic","generative_llm"])
@pytest.mark.parametrize("impact",["patient_safety","product_quality","data_integrity"])
def test_non_static_kept_out_of_critical(mt,impact):
    assert not classify_application(mt,[impact],qualified_personnel_check=True).allowed
def test_genai_noncritical_with_qualified_check_allowed():
    d=classify_application("generative_llm",["training_material"],qualified_personnel_check=True)
    assert d.allowed and not d.critical
def test_genai_noncritical_without_check_rejected():
    assert not classify_application("generative_llm",["training_material"]).allowed
def test_criticality_by_impact_not_label():
    assert is_critical(["Product_Quality"]) and not is_critical(["office_productivity"])
def test_unknown_model_type_rejected():
    with pytest.raises(ValueError): classify_application("magic",["x"])
def test_acceptance_at_least_replaced_process():
    assert check_acceptance(0.95,0.95).passed and not check_acceptance(0.949,0.95).passed
def test_independent_test_data_clean():
    assert check_independent_test_data(["a"],["b"],test_seen_by=["qa"],training_staff=["ml"]).passed
def test_independent_test_data_overlap_rejected():
    assert not check_independent_test_data(["a","b"],["b"]).passed
def test_independent_test_data_exposed_staff_rejected():
    assert not check_independent_test_data(["a"],["b"],test_seen_by=["sam"],training_staff=["sam"]).passed
def test_low_confidence_undecided(): assert confidence_decision(0.5)[0]=="undecided"
def test_high_confidence_act(): assert confidence_decision(0.9)[0]=="act"
def test_confidence_out_of_range_rejected():
    with pytest.raises(ValueError): confidence_decision(1.4)
def test_explainability_requires_record():
    assert check_explainability(["temperature, pressure"]).passed and not check_explainability([]).passed
def test_change_not_releasable_until_assessed():
    c=ChangeRequest("retrain v2"); assert not c.releasable() and "impact_assessment" in c.missing()
    c.impact_assessed=c.retest_decided=c.approved=True; assert c.releasable()
def test_intended_use_needs_three_parts():
    assert intended_use_complete("classify vials","camera images","operator confirms rejects")
    assert not intended_use_complete("classify vials","","operator confirms")
