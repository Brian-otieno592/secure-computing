# Course 1 - Module 1: Introduction to Cybersecurity & Core Principles

**Course**: Course 1: Foundations of Cybersecurity
**Module**: Module 1 — Foundations of Cybersecurity
**Status**: ✅ Completed

---

## 📘 Course Overview
This module lays the groundwork for the Google Cybersecurity Certificate, establishing fundamental concepts, security mindsets, core security principles, and the role of security professionals within modern business organizations.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. What is Cybersecurity?
- **Definition**: Cybersecurity is the practice of protecting systems, networks, devices, programs, and data from digital attacks, damage, or unauthorized access.
- **Core Objective**: Maintain business continuity, safeguard sensitive digital assets, protect user privacy, and mitigate operational and financial risk.
- **Primary Attack Surface Areas**:
  - *Endpoints*: Laptops, workstations, mobile devices, servers.
  - *Networks*: Local networks, routers, switches, cloud environments, Wi-Fi networks.
  - *Applications*: Web applications, APIs, databases, software systems.
  - *Humans*: Employees, vendors, partners (targeted through social engineering).

---

### 2. The CIA Triad
The **CIA Triad** is the foundational model guiding information security policies and risk management across organizations:

```
          [ Confidentiality ]
                 /   \
                /     \
               /       \
     [ Integrity ]---[ Availability ]
```

1. **Confidentiality**: Ensuring sensitive information is accessible only to authorized users, processes, or devices.
   - *Mechanisms*: Data encryption (at rest and in transit), Multi-Factor Authentication (MFA), Access Control Lists (ACLs), role-based access control (RBAC), data masking.
   - *Threat Examples*: Data breaches, unauthorized file access, shoulder surfing, packet sniffing.
2. **Integrity**: Ensuring data remains accurate, complete, reliable, and untampered with throughout its lifecycle.
   - *Mechanisms*: Cryptographic hashing (SHA-256), digital signatures, checksums, version control, strict write permissions.
   - *Threat Examples*: Unauthorized database modification, man-in-the-middle data alteration, malware corruption.
3. **Availability**: Ensuring information systems, network infrastructure, and application services are accessible to authorized users whenever needed.
   - *Mechanisms*: System redundancy, high-availability clusters, automated failover, regular data backups, DDoS protection services, load balancing.
   - *Threat Examples*: Distributed Denial of Service (DDoS) attacks, hardware failures, power outages, ransomware encryption.

---

### 3. Core Terminology & Risk Formula
- **Asset**: Anything of value to an organization (e.g., customer databases, intellectual property, hardware, reputation, personnel).
- **Threat**: Any circumstance, event, or entity with the potential to cause harm to an asset (e.g., malware, hackers, natural disasters).
- **Vulnerability**: A weakness or flaw in an asset, system, software, or process that can be exploited by a threat.
- **Risk**: The likelihood and impact of a threat actor successfully exploiting a vulnerability to damage an asset.
- **Security Control**: A safeguard or countermeasure implemented to avoid, detect, counteract, or minimize security risks.

$$\text{Risk} = \text{Threat} \times \text{Vulnerability} \times \text{Impact}$$

---

## 🧪 Real-World Application & Scenarios
- **Scenario**: An online retail platform experiences a flood of traffic causing service downtime.
  - *Triad Impact*: **Availability** failure.
  - *Mitigation*: Deploying web application firewalls (WAF), Content Delivery Networks (CDN), and cloud DDoS mitigation rules.

---

## 📝 Key Takeaways
- Security is a continuous process, not a one-time product or setup.
- Effective security controls require balancing protection with operational usability.
