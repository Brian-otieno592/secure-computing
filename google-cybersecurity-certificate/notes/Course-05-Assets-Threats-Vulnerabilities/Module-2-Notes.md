# Course 5 - Module 2: Threat Modeling & Threat Vectors

**Course**: Course 5: Assets, Threats, and Vulnerabilities
**Module**: Module 2 — Threat Modeling & Attack Surfaces
**Status**: ✅ Completed

---

## 📘 Course Overview
Module 2 covers threat modeling frameworks (STRIDE, PASTA), evaluating attack vectors, and mapping attack surfaces to proactively counter threat actor tactics.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. STRIDE Threat Modeling Framework
Developed by Microsoft, **STRIDE** categorizes security threats:

- **S - Spoofing**: Pretending to be a valid user, device, or system (Threat to **Authenticity**).
- **T - Tampering**: Modifying data or code without authorization (Threat to **Integrity**).
- **R - Repudiation**: Denying having performed an action due to lack of logging evidence (Threat to **Non-repudiation**).
- **I - Information Disclosure**: Exposing private data to unauthorized entities (Threat to **Confidentiality**).
- **D - Denial of Service**: Disrupting system availability for legitimate users (Threat to **Availability**).
- **E - Elevation of Privilege**: Gaining higher access permissions than authorized (Threat to **Authorization**).

---

### 2. Attack Surface Analysis
- **Definition**: The total sum of all potential points (entry points, interfaces, channels) where an unauthorized user can try to enter or extract data from an environment.
- **Minimizing Attack Surface**: Disabling unused services, closing unnecessary ports, enforcing strict firewall rules, applying least privilege access.

---

## 📝 Key Takeaways
- STRIDE provides a systematic methodology for anticipating attacker behavior during system design.
