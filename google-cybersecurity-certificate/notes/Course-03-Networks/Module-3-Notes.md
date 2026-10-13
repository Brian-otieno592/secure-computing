# Course 3 - Module 3: Network Hardening, Firewalls, and Defensive Controls

**Course**: Course 3: Connect and Protect: Networks and Network Security
**Module**: Module 3 — Network Hardening & Firewalls
**Status**: ✅ Completed

---

## 📘 Course Overview
Module 3 details boundary security, firewall classifications, Virtual Private Networks (VPNs), zone isolation, and wireless security defense.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. Firewalls & Traffic Filtering
- **Stateless Firewalls**: Filters packets based solely on static rules (source/destination IP, port) without tracking active session state.
- **Stateful Firewalls**: Monitors active connection state and context, automatically allowing return traffic for established sessions.
- **Next-Generation Firewalls (NGFW)**: Integrates deep packet inspection (DPI), Intrusion Prevention Systems (IPS), application recognition, and threat intelligence.

---

### 2. Network Segmentation & Isolation
- **Subnetting & VLANs**: Segmenting physical networks into logical subnets to contain lateral movement by threat actors.
- **DMZ (Demilitarized Zone)**: Isolated perimeter subnetwork hosting public services (web, mail) to isolate internal corporate networks from external attack.
- **VPN (Virtual Private Network)**: Creates an encrypted tunnel over public networks to preserve confidentiality and data integrity in transit.

---

## 📝 Key Takeaways
- Defense-in-depth requires segmenting internal networks and validating state across all incoming traffic.
