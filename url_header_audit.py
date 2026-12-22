import argparse
import urllib.request
from urllib.error import URLError

HEADERS = [
    "Strict-Transport-Security", "Content-Security-Policy",
    "X-Content-Type-Options", "X-Frame-Options",
    "Referrer-Policy", "Permissions-Policy"
]

def main():
    parser = argparse.ArgumentParser(description="Review common HTTP security headers.")
    parser.add_argument("url", help="A URL you own or are authorized to review")
    args = parser.parse_args()
    request = urllib.request.Request(args.url, headers={"User-Agent": "Ethicalhackerbd-HeaderAudit/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            print("Status:", response.status)
            received = {k.lower(): v for k, v in response.headers.items()}
            for header in HEADERS:
                value = received.get(header.lower())
                print(f"[{'OK' if value else 'REVIEW'}] {header}: {value or 'not present'}")
    except (URLError, ValueError, TimeoutError) as exc:
        raise SystemExit(f"Request failed: {exc}")

if __name__ == "__main__":
    main()
