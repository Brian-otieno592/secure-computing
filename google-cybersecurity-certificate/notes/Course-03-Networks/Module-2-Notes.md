# Course 3 - Module 2: Protocols, Addressing, and Network Operations

## 📌 Module Overview
Module 2 covers core network protocols, transport mechanisms, IP and MAC addressing schemes, and fundamental network utility services like DNS and DHCP.

---

## 🔑 Key Topics & Notes

### 1. TCP vs. UDP
- **TCP (Transmission Control Protocol)**:
  - Connection-oriented protocol providing reliable, ordered transmission.
  - Utilizes 3-Way Handshake (`SYN` -> `SYN-ACK` -> `ACK`).
  - Implements sequence numbers, acknowledgments, and flow control mechanisms.
- **UDP (User Datagram Protocol)**:
  - Connectionless, fast, best-effort delivery protocol without packet delivery guarantees or sequencing.
  - Used for real-time traffic (DNS queries, VoIP, live video streaming).

### 2. IP & MAC Addressing
- **MAC Address**: 48-bit unique hardware identifier burned into NICs (e.g., `00:1A:2B:3C:4D:5E`). Operating at Data Link layer.
- **IPv4 Address**: 32-bit logical address written in dotted-decimal format (e.g., `192.168.1.1`).
- **IPv6 Address**: 128-bit logical address written in hexadecimal format to solve IPv4 address exhaustion.

### 3. Core Services
- **DNS (Domain Name System)**: Translates domain names to IP addresses (Port 53 UDP/TCP).
- **DHCP (Dynamic Host Configuration Protocol)**: Automatically leases IP addresses and network parameters to client machines.

---

## 💡 Key Takeaways
- Understanding handshake mechanisms and protocol headers is essential for identifying anomalous packet behavior.
