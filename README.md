# QRShield AI
### AI-Based QR Code & URL Phishing Detection System

## Overview

QRShield AI is a Machine Learning-based web application that analyzes URLs extracted from QR code images and manually entered website links to identify potential phishing threats.

It uses a trained Random Forest classifier and 18 URL-based features to generate predictions and phishing risk scores. The application also provides URL feature analysis, domain recognition, and persistent scan history.

## Key Features

- **QR Code Scanner:** Upload QR code images and decode their embedded URLs.
- **Manual URL Scanner:** Enter and analyze website URLs.
- **Machine Learning Detection:** Random Forest-based phishing and legitimate URL classification.
- **Risk Score:** Display the model's estimated phishing probability.
- **URL Feature Analysis:** Examine 18 characteristics of a URL.
- **Domain Recognition:** Recognize selected well-known domains.
- **Scan History:** Save previous scans in a local CSV file.
- **Security Report:** Download scan history as a CSV report.
- **Responsive Dashboard:** Dashboard styling for different screen sizes and themes.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Random Forest | Classification algorithm |
| OpenCV | QR image processing |
| ZXing-C++ | QR code decoding |
| Joblib | Model persistence |

## URL Features

The model uses 18 URL features:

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

The application creates `scan_history.csv` automatically when scan results are saved. It is not required to be included in the repository.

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

The project includes a Random Forest training script.

To train the model using the extracted feature dataset:

```bash
python train_model.py
```

The training script uses `dataset/extracted_features.csv` and saves the trained model and feature names inside the `model/` directory.

The pre-trained model is already included for running the application without retraining.

## Model Prediction

The model predicts one of two classes:

- Legitimate
- Phishing

The displayed risk score represents the model's estimated phishing probability. It is not a guarantee that a website is safe or malicious.

## Limitations

- False positive and false negative predictions are possible.
- Recognition of a well-known domain does not guarantee that every URL on it is safe.
- The application does not perform a complete website security audit.
- Detection performance depends on the training dataset and model.
- Newly created phishing URLs may not always be detected.

## Future Improvements

- Integration with real-time threat intelligence sources.
- Improved detection of previously unseen phishing URLs.
- More explainable model visualizations.
- Enhanced security analytics and reporting.
- Further improvements to the dashboard experience.

## Disclaimer

QRShield AI is developed as a cybersecurity learning and portfolio project. Its predictions are intended to assist in identifying potentially suspicious URLs and should not replace independent security verification.

---

**Project:** QRShield AI  
**Category:** Cybersecurity / Machine Learning  
**Application:** QR Code and URL Phishing Detection
