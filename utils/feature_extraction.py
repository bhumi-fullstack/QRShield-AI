
import re
from urllib.parse import urlparse

def extract_features(url):
    url = str(url).strip().lower()
    parsed = urlparse(url)

    hostname = parsed.hostname or ""
    domain_parts = hostname.split(".")

    suspicious_words = [
        "login", "verify", "update", "secure",
        "account", "banking", "confirm",
        "password", "wallet", "payment"
    ]

    shorteners = [
        "bit.ly", "tinyurl.com", "t.co",
        "goo.gl", "is.gd", "ow.ly"
    ]

    features = {
        "url_length": len(url),
        "domain_length": len(hostname),
        "path_length": len(parsed.path),
        "dot_count": url.count("."),
        "hyphen_count": url.count("-"),
        "at_count": url.count("@"),
        "question_count": url.count("?"),
        "equal_count": url.count("="),
        "https": int(parsed.scheme == "https"),
        "ip_address": int(bool(re.fullmatch(
            r"\d{1,3}(\.\d{1,3}){3}", hostname
        ))),
        "digit_count": sum(c.isdigit() for c in url),
        "subdomain_count": max(0, len(domain_parts) - 2),
        "path_depth": len([p for p in parsed.path.split("/") if p]),
        "query_length": len(parsed.query),
        "suspicious_words": int(any(
            word in url for word in suspicious_words
        )),
        "shortened_url": int(hostname in shorteners),
        "punycode": int("xn--" in hostname),
        "has_port": int(parsed.port is not None) if parsed.port else 0
    }

    return features
