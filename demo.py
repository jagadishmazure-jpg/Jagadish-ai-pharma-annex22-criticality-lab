from annex22_criticality import *
print("NorthHarvest Biologics (fictional) - criticality gate demo")
for mt,imp,q in [("static_deterministic",["product_quality"],False),
                 ("generative_llm",["product_quality"],True),
                 ("generative_llm",["training_material"],True),
                 ("generative_llm",["training_material"],False),
                 ("probabilistic",["data_integrity"],True)]:
    d=classify_application(mt,imp,qualified_personnel_check=q)
    print(f"{mt} impacts={imp} qualified_check={q} -> allowed={d.allowed} critical={d.critical} | {d.reason}")
print(check_acceptance(0.97,0.95)); print(check_acceptance(0.90,0.95))
print(check_independent_test_data(["t1","t2"],["s1","s2"]))
print("confidence 0.62:",confidence_decision(0.62)); print("confidence 0.91:",confidence_decision(0.91))
