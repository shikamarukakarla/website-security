"""
Passive website security observation helper.
Makes one ordinary HTTPS GET request per target to read response headers
and TLS certificate metadata. It does NOT crawl, fuzz, brute-force,
probe ports, submit forms, or attempt exploitation.
Use only on the public domains listed in targets.csv.
"""
import csv
import json
import socket
import ssl
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = ROOT / "targets.csv"
OUT = ROOT / "evidence" / "passive_observations.json"

def inspect(domain):
    result = {"domain": domain, "checked_at_utc": datetime.now(timezone.utc).isoformat()}
    context = ssl.create_default_context()
    try:
        with socket.create_connection((domain, 443), timeout=10) as raw:
            with context.wrap_socket(raw, server_hostname=domain) as tls:
                cert = tls.getpeercert()
                result["tls_version_negotiated"] = tls.version()
                result["cipher"] = tls.cipher()[0] if tls.cipher() else None
                result["certificate_subject"] = dict(x[0] for x in cert.get("subject", []))
                result["certificate_issuer"] = dict(x[0] for x in cert.get("issuer", []))
                result["certificate_not_after"] = cert.get("notAfter")
                result["certificate_not_before"] = cert.get("notBefore")
        req = urllib.request.Request(
            "https://" + domain + "/",
            headers={"User-Agent": "Educational-Passive-Security-Check/1.0"}
        )
        with urllib.request.urlopen(req, timeout=15) as response:
            result["http_status"] = response.status
            result["final_url"] = response.geturl()
            result["headers"] = {k.lower(): v for k, v in response.headers.items()}
    except Exception as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    return result

def main():
    with TARGETS.open(newline="", encoding="utf-8") as f:
        domains = [row["domain"].strip() for row in csv.DictReader(f)]
    observations = [inspect(domain) for domain in domains]
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(observations, indent=2), encoding="utf-8")
    print(f"Saved passive observations to {OUT}")
    for item in observations:
        print(item["domain"], "->", item.get("http_status", item.get("error")))
if __name__ == "__main__":
    main()
