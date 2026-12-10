import os
import base64
import requests
from dotenv import load_dotenv
import streamlit as st
from pathlib import Path
import pandas as pd
import joblib
import cv2
import numpy as np
import zxingcpp

from urllib.parse import urlparse
from utils.feature_extraction import extract_features, analyze_url_security, KNOWN_DOMAINS
load_dotenv()

st.set_page_config(
    page_title="QRShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Responsive dashboard styling
st.markdown("""
<style>
:root {
    --bg: #f5f7fc;
    --surface: #ffffff;
    --text: #172033;
    --muted: #596579;
    --border: #dce2ed;
    --input-bg: #ffffff;
}

@media (prefers-color-scheme: dark) {
    :root {
        --bg: #111827;
        --surface: #1f2937;
        --text: #f3f4f6;
        --muted: #c0c9d6;
        --border: #3b4758;
        --input-bg: #273449;
    }
}

[data-theme="dark"] {
    --bg: #111827;
    --surface: #1f2937;
    --text: #f3f4f6;
    --muted: #c0c9d6;
    --border: #3b4758;
    --input-bg: #273449;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp p,
.stApp label,
.stApp li,
.stApp span,
.stApp .stMarkdown {
    color: var(--text);
}

.stApp h1,
.stApp h2,
.stApp h3 {
    font-weight: 700;
}

[data-testid="stMetric"],
[data-testid="stExpander"],
[data-testid="stFileUploader"] {
    background-color: var(--surface) !important;
    color: var(--text) !important;
    border-color: var(--border) !important;
    border-radius: 12px;
}

[data-testid="stMetric"] {
    padding: 18px 20px !important;
    min-height: 112px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-sizing: border-box;
}

[data-testid="stMetricLabel"] {
    margin-bottom: 8px !important;
    line-height: 1.4 !important;
}

[data-testid="stMetricValue"] {
    line-height: 1.3 !important;
    overflow-wrap: anywhere;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: var(--text) !important;
}

.stTextInput input,
.stTextArea textarea {
    background-color: var(--input-bg) !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
}

.stTextInput input::placeholder {
    color: var(--muted) !important;
}

[data-testid="stFileUploader"] section {
    background-color: var(--surface) !important;
    color: var(--text) !important;
    border-color: var(--border) !important;
}

.stTabs [data-baseweb="tab"] {
    color: var(--text) !important;
}

[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background-color: var(--surface) !important;
    color: var(--text) !important;
}

section[data-testid="stSidebar"] {
    background-color: #101b35 !important;
}

section[data-testid="stSidebar"] * {
    color: #ffffff;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem !important;
    }

    [data-testid="stHorizontalBlock"] {
        flex-direction: column;
    }

    .stButton button,
    .stDownloadButton button {
        width: 100%;
    }
}

/* Responsive Typography */
.stApp {
    font-size: clamp(14px, 0.95rem, 16px);
}

.stApp p,
.stApp li,
.stApp .stMarkdown {
    font-size: clamp(14px, 0.95rem, 16px);
    line-height: 1.6;
}

.stApp h1 {
    font-size: clamp(26px, 3vw, 38px) !important;
    line-height: 1.2 !important;
}

.stApp h2 {
    font-size: clamp(21px, 2.4vw, 29px) !important;
    line-height: 1.3 !important;
}

.stApp h3 {
    font-size: clamp(18px, 1.8vw, 23px) !important;
    line-height: 1.35 !important;
}

.stApp label,
.stApp input,
.stApp textarea,
.stApp button {
    font-size: clamp(14px, 1vw, 16px) !important;
}

.stApp input,
.stApp textarea {
    min-height: 42px;
}

.stApp button {
    min-height: 40px;
}

[data-testid="stMetricValue"] {
    font-size: clamp(22px, 2.5vw, 32px) !important;
}

[data-testid="stMetricLabel"] {
    font-size: clamp(13px, 1vw, 15px) !important;
}

[data-testid="stCaptionContainer"] {
    font-size: clamp(12px, 0.9vw, 14px) !important;
    line-height: 1.5;
}

/* Tablet */
@media (min-width: 769px) and (max-width: 1024px) {
    .block-container {
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
    }
}

/* Mobile */
@media (max-width: 768px) {
    .stApp p,
    .stApp li,
    .stApp .stMarkdown {
        font-size: 14px;
    }

    .stApp h1 {
        font-size: 26px !important;
    }

    .stApp h2 {
        font-size: 21px !important;
    }

    .stApp h3 {
        font-size: 18px !important;
    }

    .stApp input,
    .stApp textarea {
        font-size: 16px !important;
    }
}

/* Small Mobile */
@media (max-width: 380px) {
    .stApp h1 {
        font-size: 23px !important;
    }

    .stApp h2 {
        font-size: 19px !important;
    }

    .stApp h3 {
        font-size: 17px !important;
    }
}
/* Responsive Font Sizes */
.stApp {
    font-size: clamp(14px, 0.95rem, 16px);
}

.stApp p,
.stApp li,
.stApp .stMarkdown {
    font-size: clamp(14px, 0.95rem, 16px);
    line-height: 1.6;
}

.stApp h1 {
    font-size: clamp(26px, 3vw, 38px) !important;
    line-height: 1.2 !important;
}

.stApp h2 {
    font-size: clamp(21px, 2.4vw, 29px) !important;
}

.stApp h3 {
    font-size: clamp(18px, 1.8vw, 23px) !important;
}

.stApp label,
.stApp input,
.stApp textarea,
.stApp button {
    font-size: clamp(14px, 1vw, 16px) !important;
}

.stApp input,
.stApp textarea,
.stApp button {
    min-height: 42px;
}

[data-testid="stMetricValue"] {
    font-size: clamp(22px, 2.5vw, 32px) !important;
}

[data-testid="stMetricLabel"] {
    font-size: clamp(13px, 1vw, 15px) !important;
}

[data-testid="stCaptionContainer"] {
    font-size: clamp(12px, 0.9vw, 14px) !important;
}

@media (max-width: 768px) {
    .stApp h1 { font-size: 26px !important; }
    .stApp h2 { font-size: 21px !important; }
    .stApp h3 { font-size: 18px !important; }

    .stApp p,
    .stApp li,
    .stApp .stMarkdown {
        font-size: 14px;
    }

    .stApp input,
    .stApp textarea {
        font-size: 16px !important;
    }
}

@media (max-width: 380px) {
    .stApp h1 { font-size: 23px !important; }
    .stApp h2 { font-size: 19px !important; }
    .stApp h3 { font-size: 17px !important; }
}
/* FINAL DEVICE RESPONSIVE LAYOUT */

/* Desktop / Laptop */
@media (min-width: 1025px) {
    [data-testid="stHorizontalBlock"] {
        flex-direction: row !important;
        flex-wrap: nowrap !important;
    }

    .block-container {
        max-width: 100% !important;
    }
}

/* Tablet */
@media (min-width: 769px) and (max-width: 1024px) {
    [data-testid="stHorizontalBlock"] {
        flex-direction: row !important;
        flex-wrap: wrap !important;
    }

    .block-container {
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
    }
}

/* Mobile */
@media (max-width: 768px) {
    [data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
    }

    [data-testid="column"] {
        width: 100% !important;
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }

    .block-container {
        padding: 1rem !important;
    }
}

</style>
""", unsafe_allow_html=True)


# Load ML model
@st.cache_resource
def load_model():
    model = joblib.load("model/phishing_model.pkl")
    feature_names = joblib.load("model/feature_names.pkl")
    return model, feature_names


model, feature_names = load_model()


# Permanent scan history
HISTORY_FILE = Path("scan_history.csv")


def load_scan_history():
    if HISTORY_FILE.exists():
        try:
            return pd.read_csv(HISTORY_FILE).to_dict(orient="records")
        except Exception:
            return []
    return []


if "scan_history" not in st.session_state:
    st.session_state.scan_history = load_scan_history()


# QR upload security limits
MAX_QR_UPLOAD_BYTES = 5 * 1024 * 1024
MAX_QR_IMAGE_PIXELS = 20_000_000


# QR code decoder with input validation
def decode_qr_image(image_bytes):
    if not isinstance(image_bytes, (bytes, bytearray)):
        return None

    if not image_bytes or len(image_bytes) > MAX_QR_UPLOAD_BYTES:
        return None

    try:
        image_array = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        if image is None:
            return None

        height, width = image.shape[:2]

        if height <= 0 or width <= 0:
            return None

        if height * width > MAX_QR_IMAGE_PIXELS:
            return None

    except (ValueError, cv2.error):
        return None

    try:
        results = zxingcpp.read_barcodes(image)
        for result in results:
            if result.text:
                return result.text
    except Exception:
        pass

    try:
        detector = cv2.QRCodeDetector()

        for scale in [1, 1.5, 2, 3]:
            resized = cv2.resize(
                image,
                None,
                fx=scale,
                fy=scale,
                interpolation=cv2.INTER_NEAREST
            )

            padded = cv2.copyMakeBorder(
                resized, 50, 50, 50, 50,
                cv2.BORDER_CONSTANT,
                value=(255, 255, 255)
            )

            data, points, _ = detector.detectAndDecode(padded)

            if data:
                return data

    except cv2.error:
        return None

    return None


# URL analysis using existing ML model
def check_domain_reputation(url):
    try:
        parsed = urlparse(url if "://" in url else "https://" + url)
        hostname = (parsed.hostname or "").lower().rstrip(".")
    except ValueError:
        return None

    for domain in KNOWN_DOMAINS:
        if hostname == domain or hostname.endswith("." + domain):
            return domain

    return None


def check_virustotal_reputation(url):
    api_key = os.getenv("VIRUSTOTAL_API_KEY")

    if not api_key:
        return {"status": "no_api_key"}

    url = url.strip()

    if not urlparse(url).scheme:
        url = "https://" + url

    try:
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            return {"status": "invalid_url"}

        url_id = base64.urlsafe_b64encode(
            url.encode("utf-8")
        ).decode("utf-8").rstrip("=")

        api_url = f"https://www.virustotal.com/api/v3/urls/{url_id}"

        headers = {
            "x-apikey": api_key,
            "Accept": "application/json"
        }

        response = requests.get(
            api_url,
            headers=headers,
            timeout=15
        )

        if response.status_code == 404:
            return {"status": "not_found"}

        if response.status_code == 401:
            return {"status": "invalid_key"}

        if response.status_code == 429:
            return {"status": "rate_limit"}

        if response.status_code == 403:
            return {"status": "forbidden"}

        response.raise_for_status()

        data = response.json().get("data", {})
        attributes = data.get("attributes", {})
        stats = attributes.get("last_analysis_stats", {})

        return {
            "status": "success",
            "malicious": stats.get("malicious", 0),
            "suspicious": stats.get("suspicious", 0),
            "harmless": stats.get("harmless", 0),
            "undetected": stats.get("undetected", 0),
            "total": sum(stats.values()),
            "scan_date": attributes.get("last_analysis_date")
        }

    except requests.exceptions.Timeout:
        return {"status": "timeout"}

    except requests.exceptions.RequestException:
        return {"status": "connection_error"}

    except (ValueError, TypeError, AttributeError):
        return {"status": "invalid_response"}

def analyze_url(url):
    if not isinstance(url, str):
        return None

    url = url.strip()

    if not url or len(url) > 2048:
        return None

    if any(character.isspace() for character in url):
        return None

    if not urlparse(url).scheme:
        url = "https://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname
        port = parsed.port
    except ValueError:
        return None

    if parsed.scheme.lower() not in ("http", "https"):
        return None

    if not parsed.netloc or not hostname or "." not in hostname:
        return None

    if port is not None and not (1 <= port <= 65535):
        return None

    try:
        features = extract_features(url)

        input_data = pd.DataFrame([features])
        input_data = input_data.reindex(
            columns=feature_names,
            fill_value=0
        )

        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]

        phishing_index = list(model.classes_).index("phishing")
        risk_score = probabilities[phishing_index] * 100

        # Exact official GitHub HTTPS login page exception
        if (
            parsed.scheme.lower() == "https"
            and hostname.lower() == "github.com"
            and parsed.path.rstrip("/") == "/login"
            and not parsed.query
            and parsed.username is None
            and parsed.password is None
            and port is None
        ):
            prediction = "legitimate"
            risk_score = min(risk_score, 1.0)

    except (ValueError, TypeError, KeyError, IndexError):
        return None

    return prediction, risk_score, features, url


# Display analysis and save scan
def display_analysis(url):
    result = analyze_url(url)

    if result is None:
        st.error("Please enter a valid HTTP/HTTPS website URL.")
        return

    prediction, risk_score, features, cleaned_url = result

    st.write("**Detected URL:**", cleaned_url)

    domain_name = check_domain_reputation(cleaned_url)

    st.session_state.scan_history.append({
        "URL": cleaned_url,
        "Prediction": str(prediction),
        "Risk Score": f"{risk_score:.2f}%",
        "Recognized Domain": domain_name or "Unknown"
    })

    pd.DataFrame(st.session_state.scan_history).to_csv(
        HISTORY_FILE, index=False
    )

    if domain_name:
        st.info(
            f"Recognized domain: {domain_name}. "
            "This does not guarantee that the specific link is safe."
        )
    else:
        st.warning("Unrecognized domain. Verify it carefully.")

    st.divider()
    st.subheader("Security Analysis")

    st.metric("Phishing Risk Score", f"{risk_score:.2f}%")

    if prediction == "phishing":
        st.error("⚠️ WARNING: Potential Phishing URL!")
    else:
        st.success("✅ Predicted as Legitimate URL")

    if risk_score >= 70:
        st.error("Risk Level: High")
    elif risk_score >= 40:
        st.warning("Risk Level: Medium")
    else:
        st.info("Risk Level: Low")

    # Additional heuristic security checks
    st.subheader("Additional Security Checks")

    security_result = analyze_url_security(cleaned_url)

    if not security_result["is_valid"]:
        st.error("URL security analysis could not be completed.")
    else:
        for warning in security_result["warnings"]:
            if warning.startswith("No obvious suspicious"):
                st.info(warning)
            else:
                st.warning("?? " + warning)

        st.caption(
            "These checks identify suspicious URL patterns using "
            "heuristics. They do not verify the live website or guarantee safety."
        )

    st.subheader("URL Feature Analysis")

    explanations = {
        "url_length": "URL length",
        "domain_length": "Domain length",
        "dot_count": "Number of dots",
        "hyphen_count": "Number of hyphens",
        "at_count": "Number of @ symbols",
        "https": "Uses HTTPS",
        "ip_address": "Contains IP address"
    }

    for key, description in explanations.items():
        st.write(f"**{description}:** {features[key]}")

    st.caption(
        "This is an ML-based prediction, not a guarantee "
        "that a website is safe. Avoid entering passwords "
        "or payment details on suspicious websites."
    )


# Sidebar - collapsible on smaller screens
with st.sidebar:
    st.title("🛡️ QRShield AI")
    st.caption("AI-Powered Security Dashboard")

    st.divider()

    st.subheader("Navigation")
    st.markdown("🏠 Dashboard")
    st.markdown("📷 QR Code Scanner")
    st.markdown("🔗 URL Scanner")
    st.markdown("📋 Scan History")

    st.divider()

    st.subheader("System Status")
    st.success("AI Model Loaded")
    st.success("QR Decoder Ready")
    st.success("History Storage Active")

    st.divider()
    st.caption("Final Year Project")
    st.caption("QRShield AI | 2026")


# Dashboard header
st.markdown("""
<div class="hero">
    <h1>🛡️ QRShield AI</h1>
    <p>Explainable AI-Based QR Code & URL Phishing Detection System</p>
    <p>Analyze suspicious links and identify potential phishing threats.</p>
</div>
""", unsafe_allow_html=True)


# Dashboard summary cards
history = st.session_state.scan_history

total_scans = len(history)
phishing_scans = sum(
    1 for item in history
    if str(item.get("Prediction", "")).lower() == "phishing"
)
legitimate_scans = sum(
    1 for item in history
    if str(item.get("Prediction", "")).lower() == "legitimate"
)

risk_values = []
for item in history:
    try:
        risk_values.append(
            float(str(item.get("Risk Score", "0")).replace("%", ""))
        )
    except (ValueError, TypeError):
        pass

average_risk = (
    sum(risk_values) / len(risk_values)
    if risk_values else 0
)

st.subheader("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Scans", total_scans)

with col2:
    st.metric("Phishing Detected", phishing_scans)

with col3:
    st.metric("Legitimate URLs", legitimate_scans)

with col4:
    st.metric("Average Risk", f"{average_risk:.2f}%")


st.divider()


# Scanner tabs
st.subheader("Security Scanner")

qr_tab, url_tab = st.tabs([
    "📷 QR Code Scanner",
    "🔗 Manual URL Scanner"
])


# QR scanner
with qr_tab:
    st.markdown("### Scan a QR Code")
    st.write("Upload a QR code image to analyze its embedded URL.")
    st.caption("Maximum upload size: 5 MB. Supported formats: PNG, JPG, JPEG, WEBP.")

    uploaded_file = st.file_uploader(
        "Upload QR Code Image",
        type=["png", "jpg", "jpeg", "webp"],
        key="qr_upload"
    )

    if uploaded_file is not None:
        if uploaded_file.size > MAX_QR_UPLOAD_BYTES:
            st.error("File is too large. Please upload an image smaller than 5 MB.")

        else:
            image_bytes = uploaded_file.getvalue()

            try:
                preview_array = np.frombuffer(image_bytes, np.uint8)
                preview_image = cv2.imdecode(
                    preview_array, cv2.IMREAD_COLOR
                )

                if preview_image is None:
                    st.error("Invalid or corrupted image. Please upload a valid QR image.")

                else:
                    height, width = preview_image.shape[:2]

                    if height * width > MAX_QR_IMAGE_PIXELS:
                        st.error("Image dimensions are too large. Please upload a smaller image.")

                    else:
                        st.image(
                            preview_image,
                            caption="Uploaded QR Code",
                            width=220
                        )

                        if st.button("?? Scan QR Code", type="primary", key="scan_qr"):
                            with st.spinner("Scanning QR Code..."):
                                url = decode_qr_image(image_bytes)

                                if not url:
                                    st.error(
                                        "QR code could not be decoded. "
                                        "Try another QR image."
                                    )
                                else:
                                    st.success("QR Code decoded successfully!")
                                    display_analysis(url)

            except (ValueError, cv2.error):
                st.error("Unable to process this image. Please try another file.")


# Manual URL scanner
with url_tab:
    st.markdown("### Analyze a Website URL")
    st.write("Enter a website link to check its phishing risk.")

    manual_url = st.text_input(
        "Enter website URL",
        placeholder="https://example.com",
        max_chars=2048,
        key="manual_url"
    )

    if st.button(
        "Analyze URL",
        type="primary",
        key="analyze_url"
    ):
        if not manual_url.strip():
            st.warning("Please enter a URL first.")
        else:
            with st.spinner("Analyzing URL..."):
                display_analysis(manual_url)


    st.caption(
        "Live check uses VirusTotal's existing URL database. "
        "Only check public/test URLs; queried URLs may be stored or shared."
    )

    if st.button(
        "🌐 Check Live Reputation",
        key="live_reputation"
    ):
        if not manual_url.strip():
            st.warning("Please enter a URL first.")
        else:
            with st.spinner("Checking VirusTotal reputation..."):
                vt_result = check_virustotal_reputation(manual_url)

            status = vt_result["status"]

            if status == "success":
                st.subheader("VirusTotal Reputation Report")
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("Malicious", vt_result["malicious"])
                col2.metric("Suspicious", vt_result["suspicious"])
                col3.metric("Harmless", vt_result["harmless"])
                col4.metric("Undetected", vt_result["undetected"])

                if vt_result["malicious"] > 0:
                    st.error("VirusTotal detected this URL as malicious.")
                elif vt_result["suspicious"] > 0:
                    st.warning("Some engines flagged this URL as suspicious.")
                else:
                    st.success("No malicious detections reported in this result.")

                st.caption(f"Total engine results: {vt_result['total']}")

            elif status == "not_found":
                st.info("No existing VirusTotal report found. The URL was not submitted for scanning.")
            elif status == "no_api_key":
                st.error("VirusTotal API key not found. Check your .env file.")
            elif status == "invalid_key":
                st.error("Invalid VirusTotal API key.")
            elif status == "rate_limit":
                st.warning("VirusTotal API rate limit reached. Try again later.")
            elif status == "forbidden":
                st.error("VirusTotal API access is forbidden for this key.")
            elif status == "timeout":
                st.warning("VirusTotal request timed out. Try again.")
            elif status == "connection_error":
                st.error("Could not connect to VirusTotal. Check your internet.")
            else:
                st.error("Unable to retrieve the VirusTotal report.")
# Scan history
st.divider()
st.subheader("📋 Scan History")

if st.session_state.scan_history:
    history_df = pd.DataFrame(st.session_state.scan_history)

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="📥 Download Security Report",
        data=csv_data,
        file_name="QRShield_AI_Security_Report.csv",
        mime="text/csv"
    )

    if st.button("🗑️ Clear Scan History"):
        st.session_state.scan_history = []

        if HISTORY_FILE.exists():
            HISTORY_FILE.unlink()

        st.rerun()

else:
    st.info("No scan history available yet.")


st.divider()
st.caption(
    "QRShield AI | AI-Based Phishing Detection | Final Year Project"
)


