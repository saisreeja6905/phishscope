def check_reputation(iocs):
    malicious_domains = [
        "phishy-login.com",
        "secure-alert.net",
        "malicious-payments.com",
        "fraudulent-mail.net"
    ]

    flagged = []

    for domain in iocs["domains"]:
        if domain.lower() in malicious_domains:
            flagged.append(domain)

    return flagged