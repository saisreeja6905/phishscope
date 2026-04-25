def evaluate_phishing(email_data, header_findings, iocs, flagged_domains):
    score = 0
    reasons = []

    body_lower = email_data["body"].lower()
    subject_lower = email_data["subject"].lower()

    suspicious_keywords = [
        "urgent",
        "verify",
        "password",
        "click here",
        "login",
        "bank",
        "suspended",
        "immediately"
    ]

    invoice_keywords = [
        "invoice",
        "payment failed",
        "update payment",
        "billing",
        "finance department",
        "attachment"
    ]

    # General phishing indicators
    for word in suspicious_keywords:
        if word in body_lower or word in subject_lower:
            score += 10
            reasons.append(f"Suspicious keyword: {word}")

    # Financial phishing indicators
    for word in invoice_keywords:
        if word in body_lower or word in subject_lower:
            score += 10
            reasons.append(f"Financial phishing indicator: {word}")

    # Header anomalies
    if header_findings:
        score += 25
        reasons.extend(header_findings)

    # Multiple URL detection
    if len(iocs["urls"]) > 2:
        score += 15
        reasons.append("Multiple URLs detected")

    # Reputation-based detection
    if flagged_domains:
        score += 40
        reasons.append("Known malicious domain detected")

    # Verdict
    if score >= 80:
        verdict = "Likely Phishing"
        severity = "Critical"
    elif score >= 60:
        verdict = "Likely Phishing"
        severity = "High"
    elif score >= 30:
        verdict = "Suspicious"
        severity = "Medium"
    else:
        verdict = "Likely Safe"
        severity = "Low"

    return {
        "score": score,
        "verdict": verdict,
        "severity": severity,
        "reasons": reasons
    }