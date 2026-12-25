#!/usr/bin/env python3
"""AHM volunteer enrollment agent.

This agent registers a device with a local AHM control server and sends
heartbeats. It does NOT create a VPN, proxy, NAT rule, or forward traffic.
"""
import argparse
import json
import signal
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

running = True


def request_json(url, method="GET", payload=None, timeout=5):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = Request(url, data=data, method=method,
                  headers={"Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=timeout) as response:
            raw = response.read()
            return response.status, json.loads(raw.decode("utf-8")) if raw else {}
    except HTTPError as exc:
        raw = exc.read()
        try:
            detail = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            detail = {"error": "HTTP request failed"}
        raise RuntimeError(detail.get("error", "HTTP request failed")) from exc
    except (URLError, TimeoutError) as exc:
        raise RuntimeError("Cannot reach AHM control server: %s" % exc) from exc


def stop_handler(_signum, _frame):
    global running
    running = False


def main():
    parser = argparse.ArgumentParser(
        description="Register this device as a voluntary AHM gateway (metadata only).")
    parser.add_argument("--server", default="http://127.0.0.1:8765",
                        help="AHM coordinator URL (default: local computer)")
    parser.add_argument("--name", required=True, help="Public display name for this node")
    parser.add_argument("--device", choices=("windows", "linux", "openwrt", "android"),
                        default="windows")
    parser.add_argument("--connection", choices=("wifi", "ethernet", "mobile"),
                        required=True)
    parser.add_argument("--max-mbps", type=int, default=5)
    parser.add_argument("--heartbeat-seconds", type=int, default=30)
    parser.add_argument("--yes-owner-consent", action="store_true",
                        help="Confirm that you own this connection or have explicit permission")
    args = parser.parse_args()

    if not args.yes_owner_consent:
        print("Only share a connection you own or are explicitly authorized to share.")
        answer = input("Do you have the owner's permission? Type YES to continue: ").strip()
        if answer != "YES":
            print("Cancelled. No gateway was registered.")
            return 2
    if not 1 <= args.max_mbps <= 1000:
        parser.error("--max-mbps must be between 1 and 1000")
    if not 10 <= args.heartbeat_seconds <= 300:
        parser.error("--heartbeat-seconds must be between 10 and 300")

    base = args.server.rstrip("/")
    print("Connecting to AHM control server:", base)
    try:
        _, health = request_json(base + "/api/health")
        if health.get("traffic_forwarding") is not False:
            raise RuntimeError("Unexpected server capability response; refusing enrollment.")
        _, result = request_json(base + "/api/gateways", "POST", {
            "name": args.name, "max_mbps": args.max_mbps,
            "device_type": args.device, "connection_type": args.connection,
            "consent": True})
    except RuntimeError as exc:
        print("Enrollment failed:", exc, file=sys.stderr)
        return 1

    gateway_id = result["gateway"]["id"]
    print("Gateway registration active:", gateway_id)
    print("IMPORTANT: this is registration and heartbeat only.")
    print("No Internet traffic is shared by this prototype.")
    signal.signal(signal.SIGINT, stop_handler)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, stop_handler)

    try:
        while running:
            time.sleep(args.heartbeat_seconds)
            if not running:
                break
            try:
                request_json(base + "/api/gateways/" + gateway_id + "/heartbeat", "POST", {})
                print("Heartbeat OK")
            except RuntimeError as exc:
                print("Heartbeat failed:", exc, file=sys.stderr)
                break
    finally:
        try:
            request_json(base + "/api/gateways/" + gateway_id, "DELETE")
            print("Gateway registration stopped.")
        except RuntimeError as exc:
            print("Could not stop registration automatically:", exc, file=sys.stderr)
            print("Use the dashboard Stop button.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
