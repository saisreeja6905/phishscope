import streamlit as st
import tempfile

from parser.email_parser import parse_email
from parser.header_analyzer import analyze_headers
from detection.ioc_extractor import extract_iocs
from detection.reputation_checker import check_reputation
from detection.phishing_rules import evaluate_phishing
from ml_predictor import predict_phishing_ml


def calculate_hybrid_score(rule_score, ml_probability):
    normalized_rule = min(rule_score, 100)

    hybrid_score = (
        0.6 * normalized_rule +
        0.4 * ml_probability
    )

    if hybrid_score >= 80:
        verdict = "Likely Phishing"
        severity = "Critical"
    elif hybrid_score >= 60:
        verdict = "Likely Phishing"
        severity = "High"
    elif hybrid_score >= 30:
        verdict = "Suspicious"
        severity = "Medium"
    else:
        verdict = "Likely Safe"
        severity = "Low"

    return round(hybrid_score, 2), verdict, severity


st.set_page_config(page_title="PhishScope", layout="wide")

st.title("📧 PhishScope")
st.subheader("Hybrid Phishing Email Threat Analysis Platform")

uploaded_file = st.file_uploader(
    "Upload an Email File (.eml)",
    type=["eml"]
)

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".eml") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    # Parse Email
    email_data = parse_email(temp_path)

    # Rule Engine Analysis
    header_findings = analyze_headers(email_data)
    iocs = extract_iocs(email_data["body"])
    flagged_domains = check_reputation(iocs)

    result = evaluate_phishing(
        email_data,
        header_findings,
        iocs,
        flagged_domains
    )

    # ML Prediction
    ml_result = predict_phishing_ml(email_data["body"])

    # Hybrid Score
    final_score, final_verdict, final_severity = calculate_hybrid_score(
        result["score"],
        ml_result["probability"]
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Email Details")
        st.write(f"**From:** {email_data['from']}")
        st.write(f"**Subject:** {email_data['subject']}")
        st.write(f"**Reply-To:** {email_data['reply_to']}")
        st.write(f"**Return-Path:** {email_data['return_path']}")

    with col2:
        st.subheader("Threat Assessment")
        st.metric("Rule Engine Score", result["score"])
        st.metric("ML Phishing Probability", f"{ml_result['probability']}%")
        st.metric("Hybrid Risk Score", final_score)
        st.metric("Severity", final_severity)
        st.metric("Final Verdict", final_verdict)

    st.divider()

    st.subheader("Detection Reasons")
    for reason in result["reasons"]:
        st.warning(reason)

    st.subheader("Extracted IOCs")
    st.json(iocs)

    if flagged_domains:
        st.subheader("Malicious Domains Detected")
        for domain in flagged_domains:
            st.error(domain)

    st.subheader("Email Body Preview")
    st.code(email_data["body"][:2000])