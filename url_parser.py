"""
url_parser.py
Breaks URL into its parts. Never visits the URL.
"""

from dataclasses import dataclass
from urllib.parse import urlsplit

import tldextract

# offline mode: uses the suffix list that comes with the
# tldextract instead of downloading it.
_extract = tldextract.TLDExtract(suffix_list_urls=())


@dataclass
class ParsedURL:
    original: str
    url: str
    scheme: str
    username: str
    hostname: str
    subdomain: str
    domain: str
    suffix: str
    path: str
    query: str



def parse_url(raw: str) -> ParsedURL:
    """Take a URL string and return a ParsedURL."""
    url = raw.strip()

    if "://" not in url:
        url = "http://" + url
    
    parts = urlsplit(url)
    hostname = parts.hostname or ""

    ext = _extract(hostname)

    return ParsedURL(
        original=raw,
        url=url,
        scheme=parts.scheme,
        username=parts.username or "",
        hostname=hostname,
        subdomain=ext.subdomain,
        domain=ext.domain,
        suffix=ext.suffix,
        path=parts.path,
        query=parts.query,
    )



if __name__ == "__main__":
    tests = [
        "https://www.bbc.co.uk/news",
        "example.com/login",
        "http://paypal.com@evil-site.net/verify",
        "http://secure.login.paypal.xyz/verify?id=1",
        "http://192.168.1.50/login.php",
    ]
    for t in tests:
        p = parse_url(t)
        print(f"URL:    {p.original}")
        print(f"  host:     {p.hostname}")
        print(f"  subdomain: {p.subdomain}")
        print(f"  domain     {p.domain}")
        print(f"  suffix     {p.suffix}")
        print(f"  username:  {p.username}")
        print(f"  path:      {p.path}")
        print()