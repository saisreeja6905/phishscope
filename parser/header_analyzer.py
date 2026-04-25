def analyze_headers(email_data):
    findings = []

    from_domain = email_data["from"].split("@")[-1] if email_data["from"] else ""
    return_domain = email_data["return_path"].split("@")[-1].replace(">", "") if email_data["return_path"] else ""

    if from_domain and return_domain and from_domain != return_domain:
        findings.append("Possible sender spoofing detected")

    if len(email_data["received"]) > 5:
        findings.append("Unusual number of mail relays")

    return findings