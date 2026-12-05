#!/usr/bin/env bash
# =============================================================
# ip-reputation-check.sh
# Bulk IP reputation lookup using AbuseIPDB API
# confidential-computing/tools/
#
# Usage:
#   export ABUSEIPDB_KEY="your_api_key"       # get free key at abuseipdb.com
#   ./ip-reputation-check.sh ip1 ip2 ip3
#   cat suspicious_ips.txt | ./ip-reputation-check.sh
#   cat /var/log/suricata/eve.json | jq -r 'select(.event_type=="alert") | .src_ip' | sort -u | ./ip-reputation-check.sh
# =============================================================
set -uo pipefail

API_KEY="${ABUSEIPDB_KEY:-}"
if [[ -z "$API_KEY" ]]; then
    echo "[ERROR] Set ABUSEIPDB_KEY environment variable first."
    echo "        Get a free key at: https://www.abuseipdb.com/api"
    exit 1
fi

check_ip() {
    local ip="$1"
    response=$(curl -sG "https://api.abuseipdb.com/api/v2/check" \
        --data-urlencode "ipAddress=$ip" \
        -d "maxAgeInDays=90" \
        -H "Key: $API_KEY" \
        -H "Accept: application/json" 2>/dev/null)

    if echo "$response" | jq -e '.data' &>/dev/null; then
        score=$(echo "$response" | jq -r '.data.abuseConfidenceScore')
        country=$(echo "$response" | jq -r '.data.countryCode')
        reports=$(echo "$response" | jq -r '.data.totalReports')
        isp=$(echo "$response" | jq -r '.data.isp // "unknown"')

        if   [[ "$score" -ge 80 ]]; then level="🔴 HIGH"
        elif [[ "$score" -ge 40 ]]; then level="🟡 MED"
        else                              level="🟢 LOW"
        fi
        printf "%-18s  %s (%3d%%)  reports:%-5s  country:%-3s  isp:%s\n" \
            "$ip" "$level" "$score" "$reports" "$country" "$isp"
    else
        printf "%-18s  [ERROR] %s\n" "$ip" "$(echo "$response" | jq -r '.errors[0].detail // "API error"')"
    fi
    sleep 0.3  # rate limit: 1000 req/day on free plan
}

echo "IP Reputation Check — AbuseIPDB"
echo "================================"

if [[ -t 0 ]]; then
    # Arguments mode
    for ip in "$@"; do
        check_ip "$ip"
    done
else
    # Stdin mode
    while IFS= read -r ip; do
        [[ -n "$ip" ]] && check_ip "$ip"
    done
fi
