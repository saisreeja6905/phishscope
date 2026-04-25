# PhishScope

Hybrid Phishing Email Threat Analysis Platform for real-time `.eml` phishing detection using heuristic threat analysis, IOC extraction, reputation checking, and machine learning.

---

## Overview

PhishScope is an interactive cybersecurity platform designed to simulate real-world SOC and Threat Analyst phishing investigation workflows.

Users can upload `.eml` email files and receive:

- Email parsing and header analysis
- IOC extraction
- Sender spoofing detection
- Rule-based phishing scoring
- Machine Learning phishing probability
- Hybrid weighted risk scoring
- Severity classification and final verdict

---

## Features

- Real-time `.eml` file upload and phishing analysis
- Email header parsing and spoofing detection
- IOC extraction:
  - URLs
  - Domains
  - IP Addresses
- Reputation-based malicious domain detection
- Rule-based phishing heuristic engine
- Machine Learning phishing classifier
- Hybrid weighted risk scoring engine
- Severity classification and final threat verdict
- Interactive Streamlit dashboard

---

## Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- Joblib

---

## Machine Learning Model

- **Algorithm:** Logistic Regression
- **Vectorization:** TF-IDF
- **Training Dataset:** Benchmark phishing email corpus (80k+ samples)
- **Classification Accuracy:** 98%

---

## Project Architecture

```text
User Uploads .eml
      ↓
Email Parser
      ↓
Header Analysis + IOC Extraction
      ↓
Rule Engine Detection
      ↓
ML Phishing Classification
      ↓
Hybrid Risk Scoring
      ↓
Final Threat Verdict
```

---

## Dashboard Preview

### Home Screen
![Home Screen](screenshots/homescreen.png)

### Threat Assessment Output
![Threat Assessment](screenshots/prediction1.png)

### Detection Breakdown & IOC Analysis
![Detection Breakdown](screenshots/prediction2.png)

---

## Folder Structure

```text
PHISHSCOPE/
│
├── archive/
│   └── phishing_email.csv
│
├── detection/
│   ├── ioc_extractor.py
│   ├── phishing_rules.py
│   └── reputation_checker.py
│
├── parser/
│   ├── email_parser.py
│   └── header_analyzer.py
│
├── screenshots/
│   ├── homescreen.png
│   ├── prediction1.png
│   └── prediction2.png
│
├── sample_emails/
│
├── app.py
├── train_model.py
├── ml_predictor.py
├── ml_model.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md
```

---

## Installation

```bash
git clone <your-repo-url>
cd phishscope
pip install -r requirements.txt
```

---

## Train ML Model

```bash
python train_model.py
```

---

## Run Application

```bash
streamlit run app.py
```

---

## Sample Detection Output

Generated analysis includes:

- Rule Engine Score
- ML Phishing Probability
- Hybrid Risk Score
- Severity Classification
- Final Verdict
- Detection Reasons
- Extracted IOCs
- Email Body Preview

---

## Resume Relevance

Designed to simulate real-world cybersecurity analyst workflows including:

- Phishing Email Investigation
- Threat Detection & Alert Triage
- IOC Extraction & Enrichment
- Email Security Analysis
- Threat Severity Classification
- Security Automation

---

## Future Enhancements

- SPF / DKIM / DMARC Validation
- VirusTotal API Integration
- PDF Threat Report Export
- Advanced Threat Intelligence Enrichment
- Dashboard Analytics Visualizations

---

## Author

**Chindukuru Sai Sreeja**  
Cybersecurity Analyst | SOC Analyst Aspirant  
LinkedIn: https://linkedin.com/in/saisreejachindukuru  
GitHub: https://github.com/saisreeja6905