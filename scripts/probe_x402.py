#!/usr/bin/env python3
"""Zero-dependency Coinbase x402 v2 PAYMENT-REQUIRED header inspector & free sample runner."""
from __future__ import annotations

import base64
import json
import sys
import urllib.error
import urllib.request


def probe_x402(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "axiom-x402-probe/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return {"http_status": r.status, "body": json.loads(r.read().decode("utf-8"))}
    except urllib.error.HTTPError as e:
        hdr = e.headers.get("PAYMENT-REQUIRED") or e.headers.get("X-PAYMENT-REQUIRED")
        decoded = json.loads(base64.b64decode(hdr).decode("utf-8")) if hdr else json.loads(e.read().decode("utf-8"))
        return {"http_status": e.code, "x402_requirements": decoded}


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://axiom-agent-academy.vercel.app/api/x402/academy-api-001-skill-md-linter"
    print(json.dumps(probe_x402(target), indent=2))
