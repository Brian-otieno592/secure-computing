#!/usr/bin/env python3
"""
eve-alert-summary.py — Suricata eve.json Alert Summariser
confidential-computing/tools/

Usage:
    python3 eve-alert-summary.py /var/log/suricata/eve.json
    python3 eve-alert-summary.py /var/log/suricata/eve.json --top 20
    tail -f /var/log/suricata/eve.json | python3 eve-alert-summary.py -

Output: severity breakdown, top attacking IPs, top signatures, timeline
"""

import sys
import json
import argparse
from datetime import datetime
from collections import Counter, defaultdict
from pathlib import Path


def load_alerts(source: str) -> list:
    alerts = []
    stream = sys.stdin if source == "-" else open(source, encoding="utf-8", errors="replace")
    try:
        for line in stream:
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
                if event.get("event_type") == "alert":
                    alerts.append(event)
            except json.JSONDecodeError:
                continue
    finally:
        if source != "-":
            stream.close()
    return alerts


def summarise(alerts: list, top_n: int) -> str:
    if not alerts:
        return "No alerts found."

    sev_count   = Counter(a.get("alert", {}).get("severity", 0) for a in alerts)
    src_ips     = Counter(a.get("src_ip", "unknown") for a in alerts)
    signatures  = Counter(a.get("alert", {}).get("signature", "unknown") for a in alerts)
    categories  = Counter(a.get("alert", {}).get("category", "unknown") for a in alerts)
    proto_count = Counter(a.get("proto", "unknown") for a in alerts)

    # Hourly timeline
    hourly = Counter()
    for a in alerts:
        ts = a.get("timestamp", "")
        if ts:
            try:
                hour = datetime.fromisoformat(ts[:19]).strftime("%Y-%m-%d %H:00")
                hourly[hour] += 1
            except ValueError:
                pass

    sep = "=" * 62
    lines = [
        sep,
        "  SURICATA ALERT SUMMARY",
        sep,
        f"  Total alerts        : {len(alerts):,}",
        f"  Unique source IPs   : {len(src_ips)}",
        f"  Unique signatures   : {len(signatures)}",
        "",
        "── Severity Breakdown ───────────────────────────────────",
        f"  Critical (1) : {sev_count.get(1, 0):>6}",
        f"  Major    (2) : {sev_count.get(2, 0):>6}",
        f"  Minor    (3) : {sev_count.get(3, 0):>6}",
        "",
        f"── Top {top_n} Attacking Source IPs ──────────────────────────",
    ]
    for ip, count in src_ips.most_common(top_n):
        lines.append(f"  {ip:<20} {count:>6} alerts")

    lines += ["", f"── Top {top_n} Signatures ──────────────────────────────────"]
    for sig, count in signatures.most_common(top_n):
        lines.append(f"  {count:>5}  {sig[:55]}")

    lines += ["", "── Alert Categories ──────────────────────────────────────"]
    for cat, count in categories.most_common():
        lines.append(f"  {count:>5}  {cat}")

    lines += ["", "── Protocol Breakdown ────────────────────────────────────"]
    for proto, count in proto_count.most_common():
        lines.append(f"  {count:>5}  {proto}")

    if hourly:
        lines += ["", "── Hourly Timeline (alerts/hour) ────────────────────────"]
        for hour in sorted(hourly)[-24:]:
            bar = "█" * min(hourly[hour] // 5, 40)
            lines.append(f"  {hour}  {bar} {hourly[hour]}")

    lines += ["", sep]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Summarise Suricata eve.json alerts")
    parser.add_argument("input", help="Path to eve.json, or - for stdin")
    parser.add_argument("--top", type=int, default=10, help="Top N entries to show (default: 10)")
    args = parser.parse_args()

    alerts = load_alerts(args.input)
    print(summarise(alerts, args.top))


if __name__ == "__main__":
    main()
