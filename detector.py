import ipaddress

import joblib
from pathlib import Path

from url_utils import get_host

# Exact hostnames only: sites.google.com etc. can host user pages, so
# subdomains are NOT trusted automatically.
TRUSTED = {
    "google.com", "mail.google.com", "youtube.com", "wikipedia.org",
    "en.wikipedia.org", "github.com", "microsoft.com", "apple.com",
    "amazon.com", "amazon.in", "facebook.com", "instagram.com",
    "linkedin.com", "whatsapp.com", "x.com", "docs.python.org",
}

model = joblib.load(Path(__file__).with_name("phishing_model.pkl"))


def is_raw_ip(host: str) -> bool:
    """IPv6 addresses and IPs written as one number (IPv4 like 1.2.3.4 goes to the model)."""
    if host.isdigit() or host.startswith("0x"):
        return True
    try:
        return ipaddress.ip_address(host).version == 6
    except ValueError:
        return False


def check(url: str):
    """Return (verdict, phishing score 0-1 or None, reason)."""
    host = get_host(url)
    if is_raw_ip(host):
        return "SUSPICIOUS", None, "An IP address or number is used instead of a website name."
    if "." not in host.strip(".") or " " in host:
        return "INVALID", None, "Enter a full website address, e.g. example.com"
    if not host.isascii() or any(p.startswith("xn--") for p in host.split(".")):
        return "SUSPICIOUS", None, "The name has special characters that can imitate another website."
    if host in TRUSTED:
        return "TRUSTED", None, "The website name is on the trusted list. The rest of the link is not checked."
    score = float(model.predict_proba([host])[0][1])
    if score >= 0.80:
        verdict = "LIKELY PHISHING"
    elif score >= 0.40:
        verdict = "SUSPICIOUS"
    else:
        verdict = "LIKELY LEGITIMATE"
    return verdict, score, f"ML estimate based on the hostname: {host}"
