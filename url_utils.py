"""URL cleaning shared by training and the web app, so both see the same input."""
from urllib.parse import urlsplit


def get_host(url: str) -> str:
    # Browsers treat a backslash like "/", so do the same.
    url = url.strip().replace("\\", "/")
    if "://" not in url:
        url = "http://" + url
    try:
        host = (urlsplit(url).hostname or "").rstrip(".")
    except ValueError:
        return ""
    return host[4:] if host.startswith("www.") else host


def site_of(host: str) -> str:
    """Rough 'registered domain', used to keep one site on one side of the split."""
    parts = host.split(".")
    n = 3 if len(parts) > 2 and len(parts[-2]) <= 3 and len(parts[-1]) == 2 else 2
    return ".".join(parts[-n:])
