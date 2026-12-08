from urllib.parse import urlparse

url = "https://example.com/login"

parsed = urlparse(url)

if parsed.scheme == "https":
    print("HTTPS connection scheme detected")
else:
    print("Warning: URL does not use HTTPS")
