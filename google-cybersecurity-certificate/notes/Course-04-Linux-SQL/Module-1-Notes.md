# Course 4 - Module 1: Linux Architecture & Operating System Basics

## 📌 Module Overview
Module 1 introduces the Linux operating system, Unix shell environment, file system tree hierarchy, and basic file operations used in security environments.

---

## 🔑 Key Topics & Notes

### 1. Linux Architecture Components
- **Kernel**: The core OS component managing CPU, system memory, hardware devices, and processes.
- **Shell**: The command-line interpreter (e.g., Bash) translating user text commands into kernel operations.
- **System Utilities**: Programs for file management, networking, and system administration.

### 2. Linux Directory Structure (`FHS`)
- `/`: The root directory containing all system directories and files.
- `/bin` & `/usr/bin`: Essential user command binaries (`ls`, `cat`, `grep`).
- `/etc`: System-wide configuration files (e.g., `/etc/passwd`, `/etc/shadow`).
- `/var`: Variable data files, particularly log directories (`/var/log/auth.log`, `/var/log/syslog`).
- `/home`: User home directories.
- `/tmp`: Temporary files directory cleared on system reboot.

---

## 💡 Key Takeaways
- Knowing where log files live (`/var/log`) is crucial for Linux incident investigations.
