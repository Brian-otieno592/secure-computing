# Course 3 - Module 4: Network Packet Analysis with Wireshark & tcpdump

## 📌 Module Overview
Module 4 provides hands-on methods for capturing, filtering, and analyzing network traffic using CLI and GUI packet inspection tools to detect security threats.

---

## 🔑 Key Topics & Notes

### 1. Network Diagnostics & Recon Tools
- `ping`: Tests ICMP reachability between endpoints.
- `traceroute` / `tracert`: Traces packet hops across intermediate routers.
- `netstat` / `ss`: Displays active network socket connections and listening ports.
- `nslookup` / `dig`: Performs DNS record lookups.
- `arp`: Displays local ARP address translation cache.

### 2. Packet Analysis Tools
- **Wireshark**:
  - Graphical packet analyzer for detailed deep-packet inspection (DPI).
  - Powerful display filters (`http.request.method == "POST"`, `ip.src == 10.0.0.5`, `tcp.port == 80`).
  - "Follow TCP Stream" feature to reconstruct plaintext application communications.
- **tcpdump**:
  - Command-line packet analyzer for Linux environments.
  - Syntax examples:
    - `tcpdump -i eth0`: Capture on specific interface.
    - `tcpdump -i eth0 port 80`: Filter traffic on port 80.
    - `tcpdump -w output.pcap`: Save captured packets to file for analysis.

---

## 💡 Key Takeaways
- Packet captures reveal ground-truth evidence during network forensic investigations.
