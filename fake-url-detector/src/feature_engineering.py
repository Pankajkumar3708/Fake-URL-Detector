import re
import pandas as pd
from urllib.parse import urlparse

def extract_features(url: str) -> pd.Series:
    features = {}

    try:
        parsed = urlparse(str(url))
    except Exception:
        # broken URL → return neutral features
        return pd.Series({
            "url_length": 0,
            "domain_length": 0,
            "path_length": 0,
            "dot_count": 0,
            "hyphen_count": 0,
            "digit_count": 0,
            "has_https": 0,
            "has_at": 0,
            "has_ip": 0,
            "double_slash_redirect": 0,
            "suspicious_words": 0
        })

    features["url_length"] = len(url)
    features["domain_length"] = len(parsed.netloc)
    features["path_length"] = len(parsed.path)
    features["dot_count"] = url.count(".")
    features["hyphen_count"] = url.count("-")
    features["digit_count"] = sum(c.isdigit() for c in url)
    features["has_https"] = 1 if "https" in url else 0
    features["has_at"] = 1 if "@" in url else 0
    features["has_ip"] = 1 if re.search(r"\d+\.\d+\.\d+\.\d+", url) else 0
    features["double_slash_redirect"] = 1 if "//" in parsed.path else 0

    suspicious_words = ["login", "verify", "bank", "secure", "account"]
    features["suspicious_words"] = sum(word in url.lower() for word in suspicious_words)

    return pd.Series(features)


def build_feature_dataframe(url_series: pd.Series) -> pd.DataFrame:
    return url_series.apply(extract_features)
