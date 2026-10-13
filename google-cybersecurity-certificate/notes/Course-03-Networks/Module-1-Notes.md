# Course 3 - Module 1: Network Architecture & Reference Models

**Course**: Course 3: Connect and Protect: Networks and Network Security
**Module**: Module 1 — Network Architecture & Reference Models
**Status**: ✅ Completed

---

## 📘 Course Overview
This module explores network fundamentals, network topologies, transmission channels, and deep dives into the OSI 7-Layer Model and the TCP/IP 4-Layer Model.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. OSI 7-Layer Reference Model

| Layer # | Layer Name | PDU (Data Unit) | Core Function / Description | Hardware / Protocol Examples |
| :---: | :--- | :--- | :--- | :--- |
| **7** | **Application** | Data | Network service interfaces for end-user applications | HTTP, HTTPS, DNS, SSH, FTP, SMTP |
| **6** | **Presentation** | Data | Data translation, formatting, encryption/decryption, compression | SSL/TLS, ASCII, JPEG, MIME |
| **5** | **Session** | Data | Establishing, maintaining, and terminating sessions | NetBIOS, RPC, Sockets |
| **4** | **Transport** | Segment (TCP) / Datagram (UDP) | End-to-end communication, flow control, error recovery | TCP, UDP |
| **3** | **Network** | Packet | Logical addressing (IP) and routing across networks | IPv4, IPv6, ICMP, IPsec, Routers |
| **2** | **Data Link** | Frame | Physical MAC addressing, node-to-node frame transfer | Ethernet, Wi-Fi (802.11), Switches, ARP |
| **1** | **Physical** | Bit | Raw bit stream transmission over physical medium | Cables (CAT6, Fiber), Hubs, NICs |

---

### 2. TCP/IP 4-Layer Model Comparison

```
OSI Model Layers                     TCP/IP Model Layers
┌─────────────────────────┐          ┌─────────────────────────┐
│  7. Application         │          │                         │
│  6. Presentation        │ ───────► │  4. Application         │
│  5. Session             │          │                         │
├─────────────────────────┤          ├─────────────────────────┤
│  4. Transport           │ ───────► │  3. Transport           │
├─────────────────────────┤          ├─────────────────────────┤
│  3. Network             │ ───────► │  2. Internet            │
├─────────────────────────┤          ├─────────────────────────┤
│  2. Data Link           │ ───────► │  1. Network Access /    │
│  1. Physical            │          │     Link Layer          │
└─────────────────────────┘          └─────────────────────────┘
```

---

## 📝 Key Takeaways
- Reference models help security analysts pinpoint exactly which layer an attack or vulnerability occurs on.
