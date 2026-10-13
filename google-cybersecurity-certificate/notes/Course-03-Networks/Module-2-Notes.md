# Course 3 - Module 2: Protocols, Addressing, and Network Operations

**Course**: Course 3: Connect and Protect: Networks and Network Security
**Module**: Module 2 — Network Protocols and Addressing
**Status**: ✅ Completed

---

## 📘 Course Overview
Module 2 covers transport layer protocols, logical IP and physical MAC addressing, subnetting, and foundational network services (DNS, DHCP, ARP).

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. TCP vs. UDP Protocols
- **TCP (Transmission Control Protocol)**:
  - Connection-oriented protocol offering reliable, ordered delivery.
  - Implements flow control, error checking, and retransmission of lost packets.
  - **TCP 3-Way Handshake**:
    ```
    Client ──── SYN ─────────► Server
    Client ◄─── SYN-ACK ────── Server
    Client ──── ACK ─────────► Server
    ```
- **UDP (User Datagram Protocol)**:
  - Connectionless, fast, low-overhead transport protocol.
  - No handshakes, flow control, or delivery guarantees. Used for real-time video streaming, VoIP, and DNS queries.

---

### 2. MAC and IP Addressing
- **MAC Address**: 48-bit unique physical address assigned to NICs at manufacturing (e.g., `00:1A:2B:3C:4D:5E`).
- **IPv4 Address**: 32-bit logical address formatted as 4 dotted-decimal octets (e.g., `192.168.1.100`).
- **IPv6 Address**: 128-bit hexadecimal address resolving IPv4 address exhaustion (e.g., `2001:0db8:85a3::8a2e:0370:7334`).

---

### 3. Essential Network Utility Services
- **DNS (Domain Name System)**: Port 53 (UDP/TCP). Resolves human-readable domain names (e.g., `google.com`) to IP addresses.
- **DHCP (Dynamic Host Configuration Protocol)**: Port 67/68 (UDP). Automatically assigns IP addresses, subnet masks, default gateways, and DNS servers.
- **ARP (Address Resolution Protocol)**: Translates known IP addresses to physical MAC addresses on local network segments.

---

## 📝 Key Takeaways
- TCP provides connection reliability; UDP provides connection speed.
