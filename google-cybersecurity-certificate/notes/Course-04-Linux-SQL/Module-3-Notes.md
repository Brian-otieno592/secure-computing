# Course 4 - Module 3: Linux File Permissions & Access Control

**Course**: Course 4: Tools of the Trade: Linux and SQL
**Module**: Module 3 — File Permissions & User Access Controls
**Status**: ✅ Completed

---

## 📘 Course Overview
Module 3 explores Linux permissions, owner/group/other access rights, permission representation in octal and symbolic modes, and modifying permissions with `chmod` and `chown`.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. Linux Permission Structure

Permissions are represented in 10-character strings (e.g., `-rwxr-xr--`):
- Bit 1: File type (`-` for file, `d` for directory).
- Bits 2-4 (`rwx`): Owner/User permissions.
- Bits 5-7 (`r-x`): Group permissions.
- Bits 8-10 (`r--`): Other/World permissions.

#### Octal Value Mapping
- **Read (`r`)**: Value **4**
- **Write (`w`)**: Value **2**
- **Execute (`x`)**: Value **1**

| Octal Value | Binary | Permissions | Description |
| :---: | :---: | :---: | :--- |
| **7** | `111` | `rwx` | Read, Write, and Execute |
| **6** | `110` | `rw-` | Read and Write |
| **5** | `101` | `r-x` | Read and Execute |
| **4** | `100` | `r--` | Read only |
| **0** | `000` | `---` | No permissions |

---

### 2. Modifying Permissions & Ownership
- `chmod 755 script.sh`: Give owner `rwx`, group `r-x`, others `r-x`.
- `chmod 600 id_rsa`: Restrict private key file to owner read/write only.
- `chmod u+x script.sh`: Add execute permission to user owner symbolically.
- `chown analyst:sec_team log.txt`: Change owner to `analyst` and group to `sec_team`.

---

## 📝 Key Takeaways
- Applying the Principle of Least Privilege to file permissions prevents unauthorized privilege escalation.
