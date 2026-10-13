# Course 3 - Module 3: Network Hardening, Firewalls, and Defensive Controls

## 📌 Module Overview
Module 3 focuses on securing network boundaries, firewall architectures, Virtual Private Networks (VPNs), wireless security, and network segmentation strategies.

---

## 🔑 Key Topics & Notes

### 1. Firewalls & Perimeter Security
- **Stateless Firewalls**: Inspects individual packets based on static rules (source/destination IP, port numbers) without tracking state.
- **Stateful Firewalls**: Tracks the state of active network connections and allows responsive incoming traffic matching established connections.
- **Next-Generation Firewalls (NGFW)**: Includes deep packet inspection (DPI), Intrusion Prevention Systems (IPS), application-level control, and threat intelligence integration.

### 2. Network Isolation & VPNs
- **Network Segmentation**: Dividing physical networks into isolated virtual local area networks (VLANs) or subnets to prevent lateral movement by attackers.
- **DMZ (Demilitarized Zone)**: A perimeter network segment containing public-facing services (web, email servers) separated from the internal enterprise network.
- **VPN (Virtual Private Network)**: Encrypts network tunnels over untrusted networks (e.g., IPSec, OpenVPN, WireGuard) ensuring data confidentiality and integrity.

### 3. Wireless Security
- Encryption Standards: WPA2 (AES-CCMP), WPA3 (SAE - Simultaneous Authentication of Equals).
- Threats: Rogue Access Points, Evil Twin attacks, unencrypted open Wi-Fi sniffing.

---

## 💡 Key Takeaways
- Network segmentation ensures that a compromise in one zone does not grant access to sensitive enterprise data.
