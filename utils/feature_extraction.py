import re
import ipaddress
from difflib import SequenceMatcher
from urllib.parse import urlparse


SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl",
    "is.gd", "ow.ly", "buff.ly", "cutt.ly",
    "rb.gy", "shorturl.at", "tiny.cc", "rebrand.ly"
}

KNOWN_DOMAINS = {
    "google.com", "microsoft.com", "apple.com",
    "amazon.com", "paypal.com", "facebook.com",
    "instagram.com", "netflix.com", "github.com",
    "youtube.com", "linkedin.com", "whatsapp.com"
}

SUSPICIOUS_WORDS = [
    "login", "verify", "update", "secure",
    "account", "banking", "confirm", "password",
    "wallet", "payment"
]


def extract_features(url):
    url = str(url).strip().lower()
    parsed = urlparse(url)

    hostname = parsed.hostname or ""
    normalized_hostname = hostname[4:] if hostname.startswith("www.") else hostname
    normalized_parts = normalized_hostname.split(".") if normalized_hostname else []

    domain_suspicious_words = [
        "login", "log-in", "loguin", "verify", "secure",
        "account", "bank", "wallet", "payment", "signin",
        "confirm", "update", "password"
    ]

    domain_labels = [
        part for part in normalized_hostname.split(".") if part
    ]

    known_brands = [domain.split(".")[0] for domain in KNOWN_DOMAINS]

    brand_similarity = max(
        (
            SequenceMatcher(None, part, brand).ratio()
            for part in domain_labels
            for brand in known_brands
        ),
        default=0
    )
    domain_parts = hostname.split(".")

    try:
        port = parsed.port
    except ValueError:
        port = None

    features = {
        "url_length": len(url) - (4 if hostname.startswith("www.") else 0),
        "domain_length": len(normalized_hostname),
        "path_length": len(parsed.path),
        "dot_count": url.count(".") - (1 if hostname.startswith("www.") else 0),
        "hyphen_count": url.count("-"),
        "at_count": url.count("@"),
        "question_count": url.count("?"),
        "equal_count": url.count("="),
        "https": int(parsed.scheme == "https"),
        "ip_address": int(bool(re.fullmatch(
            r"\d{1,3}(\.\d{1,3}){3}", hostname
        ))),
        "digit_count": sum(c.isdigit() for c in url),
        "subdomain_count": max(0, len(normalized_parts) - 2),
        "path_depth": len([p for p in parsed.path.split("/") if p]),
        "query_length": len(parsed.query),
        "suspicious_words": int(any(
            word in (hostname + parsed.query).lower()
            for word in SUSPICIOUS_WORDS
        )),
        "domain_digit_count": sum(c.isdigit() for c in normalized_hostname),
        "domain_hyphen_count": normalized_hostname.count("-"),
        "domain_suspicious_words": int(any(
            word in normalized_hostname for word in domain_suspicious_words
        )),
        "brand_similarity": round(brand_similarity, 4),
        "shortened_url": int(hostname in SHORTENERS),
        "punycode": int("xn--" in hostname),
        "has_port": int(port is not None) if port else 0
    }

    return features


def analyze_url_security(url):
    raw_url = str(url).strip()
    warnings = []

    if not raw_url:
        return {
            "is_valid": False,
            "hostname": "",
            "warnings": ["URL is empty."],
            "risk_indicators": 1
        }

    normalized_url = raw_url
    if "://" not in normalized_url:
        normalized_url = "http://" + normalized_url

    try:
        parsed = urlparse(normalized_url)
        hostname = (parsed.hostname or "").lower().rstrip(".")
    except ValueError:
        return {
            "is_valid": False,
            "hostname": "",
            "warnings": ["Invalid URL format."],
            "risk_indicators": 1
        }

    if not hostname:
        return {
            "is_valid": False,
            "hostname": "",
            "warnings": ["A valid hostname could not be found."],
            "risk_indicators": 1
        }

    if parsed.scheme.lower() not in ("http", "https"):
        warnings.append("Unsupported or unusual URL scheme.")

    if parsed.username is not None or parsed.password is not None:
        warnings.append("URL contains embedded username or password information.")

    try:
        ipaddress.ip_address(hostname)
        warnings.append("URL uses an IP address instead of a domain name.")
    except ValueError:
        pass

    if hostname in SHORTENERS:
        warnings.append("Shortened URL detected. Its final destination is not verified.")

    if "xn--" in hostname or any(ord(c) > 127 for c in hostname):
        warnings.append("Internationalized domain detected. Possible homograph risk; verify the domain carefully.")

    full_url_text = (
        hostname + parsed.path + parsed.query
    ).lower()

    is_official_github_login = (
        parsed.scheme.lower() == "https"
        and (parsed.hostname or "").lower() == "github.com"
        and parsed.path.rstrip("/") == "/login"
    )

    matched_words = [
        word for word in SUSPICIOUS_WORDS
        if word in full_url_text
        and not (is_official_github_login and word == "login")
    ]

    if matched_words:
        warnings.append(
            "Suspicious keywords found: " + ", ".join(matched_words)
        )

    domain_parts = hostname.split(".")

    if len(domain_parts) > 4:
        warnings.append("Unusually high number of subdomains.")

    if hostname.count("-") >= 2:
        warnings.append("Multiple hyphens found in the domain name.")

    try:
        port = parsed.port
        if port is not None and port not in (80, 443):
            warnings.append("Non-standard port detected.")
    except ValueError:
        warnings.append("Invalid port number in URL.")

    if parsed.scheme.lower() == "http":
        warnings.append("Connection does not use HTTPS. Data may not be encrypted.")

    # Detect common digit-to-letter substitutions in lookalike domains.
    if len(domain_parts) >= 2:
        base_domain = ".".join(domain_parts[-2:])
        digit_map = str.maketrans("013458", "oieasb")
        normalized_domain = base_domain.translate(digit_map)

        if normalized_domain != base_domain and normalized_domain in KNOWN_DOMAINS:
            warnings.append(
                f"Possible lookalike domain detected. It resembles {normalized_domain}. Verify carefully."
            )

    # Check for possible lookalike domains.
    if len(domain_parts) >= 2:
        base_domain = ".".join(domain_parts[-2:])

        for known_domain in KNOWN_DOMAINS:
            similarity = SequenceMatcher(
                None, base_domain, known_domain
            ).ratio()

            if base_domain != known_domain and similarity >= 0.82:
                warnings.append(
                    f"Possible lookalike domain detected for {known_domain}. Verify carefully."
                )
                break

    if not warnings:
        warnings.append(
            "No obvious suspicious URL patterns detected. This does not guarantee safety."
        )

    return {
        "is_valid": True,
        "hostname": hostname,
        "warnings": warnings,
        "risk_indicators": len(warnings)
    }
