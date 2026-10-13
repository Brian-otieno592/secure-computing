# Module 3: Connect and Protect: Networks and Network Security

**Status**: Completed ✅

## 🌟 Course Overview
This course explores the foundations of computer networking and network security. It covers network communication architecture, key network protocols, network hardware, security defense mechanisms (firewalls, VPNs, zone segmentation), and network packet analysis using tools like Wireshark and tcpdump.

---

## 🔑 Key Concepts Learned

### 1. Network Architecture Models
- **OSI Model (7 Layers)**:
  1. *Physical*: Hardware transmission of raw bits (cables, hubs).
  2. *Data Link*: MAC addressing, framing, and node-to-node transfer (switches, Ethernet).
  3. *Network*: Logical IP addressing and packet routing across networks (routers, IPv4/IPv6).
  4. *Transport*: End-to-end data delivery and reliability (TCP, UDP).
  5. *Session*: Establishing, managing, and terminating application sessions.
  6. *Presentation*: Data format translation, encryption, and compression (SSL/TLS, ASCII).
  7. *Application*: End-user network processes and APIs (HTTP, HTTPS, DNS, SSH, FTP).
- **TCP/IP Model (4 Layers)**:
  1. *Network Access / Link*: Physical & Data Link functionality.
  2. *Internet*: IP addressing and packet routing.
  3. *Transport*: TCP/UDP segment communication.
  4. *Application*: Application-level protocols.

### 2. Network Protocols & Core Concepts
- **TCP vs. UDP**:
  - **TCP (Transmission Control Protocol)**: Connection-oriented, reliable transmission using 3-way handshake (`SYN` -> `SYN-ACK` -> `ACK`), flow control, and error checking.
  - **UDP (User Datagram Protocol)**: Connectionless, fast, lightweight transmission without guarantees (ideal for streaming, DNS queries).
- **IP & MAC Addressing**:
  - **IP Address**: Logical address assigned to devices on a network (IPv4 32-bit vs IPv6 128-bit).
  - **MAC Address**: Unique hardware identifier burned into Network Interface Cards (NICs) at the Data Link layer.
- **DNS & DHCP**:
  - **DNS (Domain Name System)**: Translates human-readable domain names to IP addresses.
  - **DHCP (Dynamic Host Configuration Protocol)**: Automatically assigns IP addresses, subnet masks, default gateways, and DNS servers to network devices.

### 3. Network Hardening & Security Controls
- **Firewalls**: Network security devices or software that monitor and filter incoming and outgoing traffic based on security rules.
  - *Stateless*: Inspects individual packets in isolation.
  - *Stateful*: Tracks connection state and context of active network sessions.
  - *Next-Generation Firewalls (NGFW)*: Adds deep packet inspection (DPI), intrusion prevention, and application-level filtering.
- **VPNs (Virtual Private Networks)**: Encrypts network traffic over public or untrusted networks to secure data in transit.
- **Network Segmentation & DMZ**: Dividing networks into isolated subnets/zones to limit lateral movement; using Demilitarized Zones (DMZ) for public-facing servers.
- **Wireless Security**: Encryption standards for Wi-Fi networks (WPA2, WPA3) and risks associated with rogue access points and Evil Twins.

### 4. Network Attacks & Vulnerabilities
- **Denial of Service (DoS / DDoS)**: Overwhelming target systems with traffic floods (e.g., SYN flood, UDP flood).
- **Man-in-the-Middle (MitM)**: Intercepting or altering communication between two parties (e.g., ARP spoofing, DNS spoofing).
- **Packet Sniffing**: Capturing network packets to analyze or extract cleartext credentials and sensitive information.

---

## 🛠️ Tools & Technologies
- **Packet Analyzers**:
  - **Wireshark**: GUI-based network packet analyzer used to inspect packet headers, analyze protocol flows, and troubleshoot network issues.
  - **tcpdump**: Command-line packet analyzer for Linux used to capture and filter live packet streams directly in the terminal.
- **Network Diagnostics**: `ping`, `traceroute` / `tracert`, `netstat` / `ss`, `nslookup` / `dig`, `arp`.

---

## 🧪 Practical Labs & Exercises
- **Wireshark Packet Analysis**: Examined packet captures (pcap files) to analyze HTTP/DNS transactions and identify unencrypted credential transmission.
- **tcpdump Command Line Capture**: Used CLI parameters to record live network interface traffic and filter by port, protocol, and target host.
- **Firewall & Network Rule Configuration**: Applied filtering rules to manage inbound/outbound connection requests and block malicious traffic patterns.

---

## 📝 Important Takeaways
- Defense-in-depth requires securing data at every network layer, from physical ports to application traffic.
- Understanding baseline normal network traffic is essential for spotting anomalies and potential attacks.
- Unencrypted transmission protocols (e.g., HTTP, FTP, Telnet) present severe risks; secure alternatives (HTTPS, SFTP, SSH) should always be enforced.

---

## 🎓 Certificate
![Module 3 Certificate](https://coursera.org/share/cb0685cc01319525b2725670bab5596d)

---

## 💭 My Reflection
Module 3 gave me a practical understanding of how data moves across global networks and how security analysts monitor and protect packet traffic. Working hands-on with packet capture tools like Wireshark and tcpdump showed me how network protocols operate under the hood and how network defenses like firewalls and network segmentation stop unauthorized access.
