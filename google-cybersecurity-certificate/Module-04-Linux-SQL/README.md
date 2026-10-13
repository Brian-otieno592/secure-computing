# Module 4: Tools of the Trade: Linux and SQL

**Status**: Completed ✅

## 🌟 Course Overview
This course provides hands-on practical experience with essential operational tools for cybersecurity analysts: the Linux operating system command line interface (CLI) and Structured Query Language (SQL). It covers navigation, file system structure, access permissions, shell operations, database querying, filtering, and joining tables for security investigation and log analysis.

---

## 🔑 Key Concepts Learned

### 1. Operating System Fundamentals & Linux CLI
- **Linux Architecture**: Operating system kernel, shell interpreter (Bash), core utilities, and directory structure (`/`, `/etc`, `/var`, `/home`, `/bin`, `/usr`).
- **Command Line Interface Navigation & Management**:
  - `pwd` (print working directory), `ls` (list files/directories with flags `-l`, `-a`, `-h`).
  - `cd` (change directory), `mkdir` (create directory), `rmdir` / `rm` (remove files/directories).
  - `cp` (copy files/folders), `mv` (move/rename files).
- **Viewing and Processing File Content**:
  - `cat`, `less`, `head`, `tail` (inspecting logs and documents).
  - `grep` (pattern matching and searching through files using regular expression filters).

### 2. Linux File Permissions & Access Control
- **Permission Types**:
  - **Read (`r` / `4`)**: Permission to view file contents or list directory contents.
  - **Write (`w` / `2`)**: Permission to modify file contents or add/remove directory entries.
  - **Execute (`x` / `1`)**: Permission to run scripts/binary files or traverse directories.
- **User Classes**:
  - **Owner / User (`u`)**: The user who owns the file.
  - **Group (`g`)**: Members of the group assigned to the file.
  - **Others (`o`)**: All other system users.
- **Modifying Permissions & Ownership**:
  - `chmod` (symbolic mode `u+x`, `g-w` or absolute octal mode `chmod 755 file.txt`).
  - `chown` (changing file owner/group).

### 3. Relational Databases & SQL for Security
- **Relational Database Structure**: Tables, primary keys, foreign keys, fields/columns, and records/rows.
- **SQL Data Retrieval**:
  - `SELECT`: Specifying columns to retrieve.
  - `FROM`: Identifying target database tables.
- **Filtering & Data Analysis**:
  - `WHERE`: Filtering rows based on logical conditions (`=`, `>`, `<`, `>=`, `<=`, `<>`).
  - `AND`, `OR`, `NOT`: Combining boolean filters.
  - `LIKE` with Wildcards (`%` for multi-character, `_` for single-character wildcard matching).
  - `IN`, `BETWEEN`: Filtering values within lists or numerical/date ranges.
- **Multi-Table Queries**:
  - `JOIN` (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`): Querying related tables across foreign keys to correlate user accounts, access logs, and employee records.

---

## 🛠️ Tools & Technologies
- **Operating Systems**: Linux / Unix Shell (Bash Terminal).
- **Database Systems**: SQL (MariaDB, PostgreSQL, MySQL Syntax).
- **CLI Search & Processing Tools**: `grep`, pipe operators (`|`), output redirection (`>`, `>>`).

---

## 🧪 Practical Labs & Exercises
- **Linux File Permissions Modification**: Analyzed directory and file permissions for critical system assets; applied `chmod` and `chown` commands to secure file access for authorized users.
- **Bash Command Line Log Analysis**: Filtered authentication logs using `grep` and pipe combinations to isolate specific IP addresses and unauthorized login attempts.
- **SQL Investigations & Filtering**: Formulated SQL queries to identify potential security incidents, query employee login logs, isolate suspicious machine IP addresses, and cross-reference database records.

---

## 📝 Important Takeaways
- Mastery of the Linux command line is fundamental for security operations, investigation, and server administration.
- Least Privilege Principle applies directly to OS file systems: users should only possess minimum necessary read, write, or execute permissions.
- SQL allows security analysts to quickly extract actionable evidence from massive security databases and event logs during incident response.

---

## 🎓 Certificate
![Module 4 Certificate](https://coursera.org/share/08e7b7b13d79b8ece335657bf6ca963f)

---

## 💭 My Reflection
Module 4 equipped me with core technical skills that cybersecurity analysts use daily. Learning Linux shell navigation and file permissions allowed me to understand access control and security on Unix systems. Mastering SQL enabled me to efficiently search through structured logs and database records to identify suspicious activity during security investigations.
