# Course 4 - Module 1: Linux Architecture & Operating System Basics

**Course**: Course 4: Tools of the Trade: Linux and SQL
**Module**: Module 1 — Operating System Fundamentals & Linux CLI
**Status**: ✅ Completed

---

## 📘 Course Overview
This module introduces the Linux operating system architecture, the Bash command-line interface (CLI), the Filesystem Hierarchy Standard (FHS), and essential commands for file system navigation.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. Linux Architecture & Components
- **Kernel**: Core interface between system hardware (CPU, RAM, disk) and running processes.
- **Shell (Bash)**: Command-line interpreter that executes user commands and scripts.
- **Filesystem Hierarchy Standard (FHS)**:
  - `/`: Root directory at the top of the tree hierarchy.
  - `/etc`: Core system configuration files (`/etc/passwd`, `/etc/shadow`, `/etc/network/interfaces`).
  - `/var/log`: System and application logs (`/var/log/auth.log`, `/var/log/syslog`).
  - `/home`: User home directories.
  - `/bin` & `/usr/bin`: Essential binary commands (`ls`, `cat`, `grep`).

---

### 2. Core File Operations Commands
- `pwd`: Print working directory.
- `ls -la`: List directory contents including hidden files (`.`) with file metadata (permissions, owner, size).
- `cd /path`: Change current working directory.
- `mkdir dir_name`: Create a new directory.
- `rm -rf dir_name`: Recursively force-delete a directory and contents.
- `cp source dest` / `mv source dest`: Copy or move/rename files.

---

## 📝 Key Takeaways
- Linux is the backbone of security infrastructure; understanding `/var/log` is vital for log investigation.
