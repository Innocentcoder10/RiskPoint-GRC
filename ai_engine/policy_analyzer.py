# ---------------------------------
# POLICY ANALYZER ENGINE
# ---------------------------------

def analyze_policy(policy_text):

    required_keywords = [
        "consent",
        "data retention",
        "data breach",
        "third party",
        "user rights",
        "personal data",
        "security controls",
        "grievance"
    ]

    missing_items = []

    score = 100

    policy_text = policy_text.lower()

    # ---------------------------------
    # CHECK MISSING CLAUSES
    # ---------------------------------

    for keyword in required_keywords:

        if keyword not in policy_text:

            missing_items.append(keyword)

            score -= 10

    # ---------------------------------
    # DETERMINE RISK LEVEL
    # ---------------------------------

    if score >= 80:

        risk_level = "LOW"

    elif score >= 50:

        risk_level = "MEDIUM"

    else:

        risk_level = "HIGH"

    # ---------------------------------
    # RETURN RESULTS
    # ---------------------------------

    return {
        "score": score,
        "risk_level": risk_level,
        "missing_items": missing_items
    }