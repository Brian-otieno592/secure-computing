# Research: Ransomware Landscape

**Date:** 2024  
**Sources:** CISA advisories, threat intel reports, MITRE ATT&CK

---

## Active Groups (2024)

| Group | Sector Targets | Ransomware | Notable TTPs | CISA Advisory |
|-------|---------------|-----------|--------------|---------------|
| **LockBit 3.0** | Healthcare, government, finance | LockBit | RaaS model; affiliates; double extortion | AA23-075A |
| **BlackCat (ALPHV)** | Critical infrastructure | BlackCat | Rust-based; cross-platform; triple extortion | AA22-264A |
| **Cl0p** | Finance, education | Cl0p | Exploits zero-days at scale (MOVEit, GoAnywhere) | AA23-158A |
| **Royal** | Healthcare, education | Royal | Former Conti members; partial encryption for speed | AA23-061A |
| **Play** | Government, manufacturing | Play | No RaaS; closed group; targets ESXi | AA23-352A |

---

## Common TTPs (MITRE ATT&CK)

### Initial Access
- **T1566.001** — Spearphishing Attachment (malicious .docm, .xlsm, .pdf)
- **T1190** — Exploit Public-Facing Application (VPN, RDP, ESXi vulnerabilities)
- **T1133** — External Remote Services (compromised RDP, VPN credentials)
- **T1078** — Valid Accounts (purchased creds from initial access brokers)

### Execution & Persistence
- **T1059.001** — PowerShell (payload delivery, lateral movement)
- **T1053.005** — Scheduled Tasks (persistence mechanism)
- **T1543.003** — Windows Service (install malicious service for persistence)

### Defence Evasion
- **T1562.001** — Disable Security Tools (terminate AV, disable Windows Defender)
- **T1070.004** — File Deletion (delete shadow copies, event logs)
- **T1027** — Obfuscated Files (packed executables, encoded PowerShell)

### Lateral Movement
- **T1021.001** — Remote Desktop Protocol (move across network once inside)
- **T1550.002** — Pass the Hash (use NTLM hashes without cracking)
- **T1021.006** — WinRM (remote management for lateral movement)

### Exfiltration (before encryption — double extortion)
- **T1048** — Exfiltration Over Alternative Protocol (Rclone to cloud storage)
- **T1567.002** — Exfiltration to Cloud Storage (Mega, AWS S3)

### Impact
- **T1486** — Data Encrypted for Impact (AES-256 or Salsa20)
- **T1490** — Inhibit System Recovery (delete VSS shadow copies)
- **T1489** — Service Stop (halt databases, backup services before encryption)

---

## Key Defensive Controls

### Prevention (reduce attack surface)
1. **Patch externally-facing services** — VPN, RDP, email gateways within 24h of critical CVE
2. **MFA everywhere** — especially VPN, RDP, admin panels, cloud consoles
3. **Disable RDP** where not needed; restrict to known IPs via firewall where it is needed
4. **Email filtering** — block .docm/.xlsm by default; sandbox attachments
5. **Least privilege** — domain users should not be local admins

### Detection (assume breach, detect early)
1. **Shadow copy deletion** — alert on `vssadmin delete shadows` or `wbadmin delete`
2. **Rclone execution** — alert on `rclone.exe` or `rclone` processes
3. **Large volume file modifications** — FIM or EDR alert on mass file rename
4. **Disabling AV/EDR** — alert on `net stop` targeting security services
5. **Scheduled task creation** — alert on new scheduled tasks from non-admin users

### Recovery (reduce blast radius)
1. **Offline backups** — 3-2-1: 3 copies, 2 media types, 1 offsite/offline
2. **Test restores** — quarterly restore test from backup (don't discover it fails during incident)
3. **Segment backups** — backup server on separate VLAN, not reachable from workstations
4. **Incident response plan** — pre-assign roles, pre-approved isolation procedures

---

## Detection Rules for Suricata

See `SIEM-Simulations-Log-Analysis/rules/local.rules` for implemented Suricata rules.

**Key ransomware indicators to detect:**
- C2 connections to known bad IPs/domains (use ET Open threat intel feed)
- Cobalt Strike default port 50050 (or beaconing intervals)
- DNS queries to high-entropy domains (DGA)
- Outbound data transfers via unusual ports (Rclone often uses port 443 to Mega)
