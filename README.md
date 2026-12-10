# QRShield AI
### Explainable AI-Based QR Code & URL Phishing Detection System

## Overview

QRShield AI is a Machine Learning-based cybersecurity web application designed to identify potentially suspicious URLs hidden inside QR codes or entered manually.

The application uses a trained Random Forest classifier and 18 URL-based features to predict whether a URL is potentially legitimate or phishing. It also performs additional rule-based security checks to highlight suspicious URL patterns and possible lookalike domains.

QRShield AI provides a simple dashboard for QR scanning, URL analysis, risk assessment, and scan history management.

## Key Features

- **QR Code Scanner:** Upload QR code images and decode embedded URLs.
- **Manual URL Scanner:** Enter website URLs for phishing analysis.
- **Machine Learning Detection:** Random Forest classification of legitimate and phishing URLs.
- **Phishing Risk Score:** Display the model-estimated phishing probability.
- **URL Feature Analysis:** Examine 18 URL characteristics used by the ML model.
- **Lookalike Domain Detection:** Identify some suspicious domains that resemble well-known domains.
- **URL Shortener Detection:** Flag commonly used URL shortening services.
- **Suspicious Pattern Detection:** Highlight suspicious keywords, IP-based URLs, unusual ports, embedded credentials, and other URL patterns.
- **HTTPS Security Warning:** Warn when a URL uses HTTP instead of HTTPS.
- **Domain Recognition:** Recognize selected well-known domains without treating recognition as proof of safety.
- **Input Validation:** Validate URL inputs and QR image uploads.
- **Scan History:** Store previous scan results in a local CSV file.
- **CSV Report:** Download scan history for reporting.
- **Responsive Dashboard:** Adapt the dashboard layout to different screen sizes.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application and dashboard |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest | Classification algorithm |
| OpenCV | QR image processing |
| ZXing-C++ | QR code decoding |
| Joblib | Model persistence |

## Machine Learning Model

QRShield AI uses a Random Forest classifier trained on URL-based features.

The model uses 18 features:

1. URL length
2. Domain length
3. Path length
4. Dot count
5. Hyphen count
6. At-symbol count
7. Question-mark count
8. Equal-sign count
9. HTTPS indicator
10. IP address indicator
11. Digit count
12. Subdomain count
13. Path depth
14. Query length
15. Suspicious word count
16. Shortened URL indicator
17. Punycode indicator
18. Port indicator

### Model Evaluation

The model was evaluated using a domain-separated train/test split to reduce overlap between domains in the training and testing datasets.

- **Algorithm:** Random Forest Classifier
- **Number of features:** 18
- **Observed test accuracy:** 99.58%

Evaluation results depend on the dataset and test conditions. They do not guarantee the same performance on newly encountered URLs.

## Additional URL Security Checks

Alongside machine learning predictions, the application performs rule-based URL security analysis.

These checks include:

- Detection of commonly used URL shorteners.
- Identification of possible lookalike domains.
- Detection of Punycode and internationalized domain indicators.
- Identification of suspicious URL keywords.
- Detection of IP-address-based URLs.
- Warnings for insecure HTTP connections.
- Detection of unusual ports and embedded credentials.

These checks are heuristic-based. They do not perform live website reputation verification or a complete website security audit.

## Project Structure

```text
QRShield-AI/
│
├── dataset/
│   ├── phishing_urls.csv
│   └── extracted_features.csv
│
├── model/
│   ├── phishing_model.pkl
│   └── feature_names.pkl
│
├── utils/
│   ├── feature_extraction.py
│   └── qr_decoder.py
│
├── app.py
├── train_model.py
├── extract_dataset_features.py
├── requirements.txt
├── .gitignore
└── README.md
```

The application automatically creates `scan_history.csv` when scan results are saved. This file is not required in the repository.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bhumi-fullstack/QRShield-AI.git
```

### 2. Navigate to the project directory

```bash
cd QRShield-AI
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## Model Training

To train the Random Forest model using the extracted feature dataset:

```bash
python train_model.py
```

The training script uses `dataset/extracted_features.csv` and saves the trained model and feature names in the `model/` directory.

The pre-trained model is included so that the application can run without retraining.

## Model Predictions

The model predicts one of two classes:

- **Legitimate**
- **Phishing**

The displayed risk score represents the model-estimated probability of phishing. It should be interpreted as an estimate, not a definitive security verdict.

## Limitations

- False-positive and false-negative predictions are possible.
- A recognized domain does not guarantee that every URL on it is safe.
- Lookalike detection uses heuristic checks and cannot identify every possible impersonation.
- The application does not fetch or inspect the live content of unknown websites.
- URL security checks do not replace professional security tools.
- Newly created phishing URLs may not always be detected.
- Model performance depends on the quality and coverage of the training dataset.

## Future Improvements

- Integration with trusted real-time threat intelligence sources.
- Improved detection of previously unseen phishing URLs.
- More advanced domain impersonation detection.
- Enhanced security analytics and reporting.
- Further improvements to dashboard usability.

## Disclaimer

QRShield AI is developed as a cybersecurity learning and portfolio project. Its predictions and security warnings are intended to assist in identifying potentially suspicious URLs. They should not replace independent security verification or professional cybersecurity tools.

---

**Project:** QRShield AI  
**Category:** Cybersecurity / Machine Learning  
**Application:** QR Code and URL Phishing Detection## Copyright Notice

Copyright (c) 2026 Bhumika. All rights reserved.

This project and its original source code are protected by copyright.
No permission is granted to copy, modify, redistribute, publish, or use
this work commercially without prior written permission from the copyright owner.

Third-party libraries and datasets remain subject to their respective licenses.

## 🚀 Live Demo

[Click here to use QRShield-AI](https://qrshield-ai-lkmcmoykduxxwgmz6wcbzm.streamlit.app/)

