# Lab 01: Network Reconnaissance with Nmap

**Date:** 2024  
**Tools:** nmap  
**Environment:** Local network / TryHackMe / HackTheBox (authorised target)  
**Objective:** Enumerate open ports, services, and OS on a target — document methodology

---

## Setup

```bash
# Target: authorised test machine (replace with your own)
TARGET=10.10.10.1
# Or use scanme.nmap.org — explicitly authorised for scanning
TARGET=scanme.nmap.org
```

---

## Phase 1: Host Discovery

```bash
# Ping sweep — find live hosts in subnet
nmap -sn 10.10.10.0/24

# Output interpretation:
# "Host is up" — ICMP response or TCP ACK
# Check /proc/net/arp for hosts that blocked ICMP but accepted ARP
```

---

## Phase 2: Port Scanning

```bash
# Fast scan — top 1000 ports
nmap -F $TARGET

# Full port scan — all 65535
nmap -p- --min-rate=1000 $TARGET

# Specific ports
nmap -p 22,80,443,3389,8080,8443 $TARGET
```

**Findings table:**

| Port | State | Protocol | Notes |
|------|-------|---------|-------|
| 22 | open | SSH | Record version for CVE lookup |
| 80 | open | HTTP | Note redirect behaviour |
| 443 | open | HTTPS | Check TLS version |

---

## Phase 3: Service and Version Detection

```bash
nmap -sV $TARGET
# -sV: probe open ports to determine service/version
```

**What to record:**
- Exact service version (e.g. `OpenSSH 8.9p1`)
- Cross-reference with NVD: `https://nvd.nist.gov/vuln/search?query=openssh+8.9`

---

## Phase 4: OS Detection + Default Scripts

```bash
sudo nmap -sC -sV -O $TARGET -oA nmap_full_$TARGET

# -sC: default NSE scripts (safe, non-intrusive)
# -sV: service versions
# -O:  OS fingerprinting (requires root)
# -oA: save output in all formats (.nmap, .xml, .gnmap)
```

---

## Phase 5: Targeted Vulnerability Scripts

```bash
# Check for specific CVEs and misconfigs
sudo nmap --script vuln $TARGET

# SSL/TLS configuration
sudo nmap -p 443 --script ssl-enum-ciphers $TARGET

# SMB vulnerabilities (if port 445 open)
sudo nmap -p 445 --script smb-vuln-ms17-010 $TARGET

# HTTP security headers
sudo nmap -p 80,443 --script http-security-headers $TARGET
```

---

## Findings Summary

| Check | Result | Risk |
|-------|--------|------|
| SSH version | OpenSSH 8.9p1 | Low — recent version |
| TLS version | TLS 1.2 + 1.3 | Low — no TLS 1.0/1.1 |
| Security headers | X-Frame-Options missing | Low |
| SMB | Port closed | N/A |

---

## Lessons Learned

- Always save output with `-oA` — grep-able `.gnmap` is useful for scripting
- `--min-rate` speeds up full scans but may miss filtered ports on lossy networks
- Version detection alone is not a vulnerability — check the specific CVE for exploitability
