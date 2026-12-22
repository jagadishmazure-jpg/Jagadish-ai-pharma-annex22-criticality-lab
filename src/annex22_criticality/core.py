"""Criticality and model-type gate for a fictional company.

NorthHarvest Biologics is fictional. Offline, deterministic, standard library only.
Models the direction of a draft EU GMP annex as described in the companion
document. Draft status matters: this is not legal advice and not a compliance
determination. Always check the current adopted text.
"""
from dataclasses import dataclass

MODEL_TYPES=("static_deterministic","dynamic_learning","probabilistic","generative_llm")
CRITICAL_IMPACTS=("patient_safety","product_quality","data_integrity")

@dataclass(frozen=True)
class GateDecision:
    allowed:bool; critical:bool; reason:str; conditions:tuple=()

def is_critical(impacts):
    return any(str(i).strip().lower() in CRITICAL_IMPACTS for i in impacts)

def classify_application(model_type, impacts, qualified_personnel_check=False):
    """Static deterministic models are the draft's critical-application scope;
    dynamic, probabilistic, and generative models are kept out of critical use.
    Non-critical use of other model types needs qualified personnel checking."""
    mt=str(model_type).strip().lower()
    if mt not in MODEL_TYPES: raise ValueError(f"unknown model type: {model_type}")
    critical=is_critical(impacts)
    if critical and mt!="static_deterministic":
        return GateDecision(False,True,
            f"{mt} model must not be used in a critical GMP application under the draft direction",
            ("redesign to static deterministic, or move the use to non-critical with controls",))
    if critical:
        return GateDecision(True,True,"static deterministic model in critical use, subject to full controls",
            ("intended use","acceptance criteria","independent test data","explainability",
             "confidence threshold","controlled change"))
    if mt!="static_deterministic" and not qualified_personnel_check:
        return GateDecision(False,False,"non-critical use of this model type needs qualified personnel checking outputs",
            ("name the qualified checker role","record the check",))
    return GateDecision(True,False,"non-critical application",
        ("qualified personnel check outputs",) if mt!="static_deterministic" else ("standard controls",))

@dataclass(frozen=True)
class ControlCheck:
    name:str; passed:bool; detail:str

def check_acceptance(model_performance, replaced_process_performance):
    ok=model_performance>=replaced_process_performance
    return ControlCheck("acceptance_criteria",ok,
        f"model={model_performance} vs replaced process={replaced_process_performance}; must be at least as high")

def check_independent_test_data(training_ids, test_ids, test_seen_by=(), training_staff=()):
    overlap=set(training_ids)&set(test_ids)
    exposed=set(test_seen_by)&set(training_staff)
    ok=not overlap and not exposed
    detail="test data separate and unseen by training staff" if ok else f"overlap={sorted(overlap)} exposed_staff={sorted(exposed)}"
    return ControlCheck("independent_test_data",ok,detail)

def confidence_decision(score, threshold=0.80):
    if not 0.0<=score<=1.0: raise ValueError("confidence score must be between 0 and 1")
    if score<threshold: return ("undecided","below threshold: flag, do not act")
    return ("act","at or above threshold")

def check_explainability(feature_records):
    ok=bool(feature_records) and all(str(r).strip() for r in feature_records)
    return ControlCheck("explainability",ok,"features driving each test decision recorded" if ok else "no feature record")

@dataclass
class ChangeRequest:
    description:str; impact_assessed:bool=False; retest_decided:bool=False; approved:bool=False
    def releasable(self):
        return bool(self.description.strip()) and self.impact_assessed and self.retest_decided and self.approved
    def missing(self):
        m=[]
        if not self.impact_assessed: m.append("impact_assessment")
        if not self.retest_decided: m.append("retest_decision")
        if not self.approved: m.append("approval")
        return tuple(m)

def intended_use_complete(description, data, operator_responsibilities):
    return bool(str(description).strip() and str(data).strip() and str(operator_responsibilities).strip())
