"""Eval gate: bypass and reject paths must fail closed."""
from annex22_criticality import *
checks=[]
def check(name,cond): checks.append((name,bool(cond))); print(("PASS" if cond else "FAIL"),name)
check("genai cannot enter critical use even with a checker",
      not classify_application("generative_llm",["patient_safety"],qualified_personnel_check=True).allowed)
check("dynamic model cannot enter critical use",
      not classify_application("dynamic_learning",["data_integrity"],qualified_personnel_check=True).allowed)
check("non-critical genai without qualified check rejected",
      not classify_application("generative_llm",["drafting"]).allowed)
check("acceptance below replaced process rejected", not check_acceptance(0.8,0.95).passed)
check("leaked test data rejected", not check_independent_test_data(["a"],["a"]).passed)
check("low confidence is undecided, not acted on", confidence_decision(0.3)[0]=="undecided")
check("unassessed change not releasable", not ChangeRequest("new prompt").releasable())
check("static deterministic critical path allowed with controls",
      classify_application("static_deterministic",["product_quality"]).allowed)
raise SystemExit(0 if all(v for _,v in checks) else 1)
