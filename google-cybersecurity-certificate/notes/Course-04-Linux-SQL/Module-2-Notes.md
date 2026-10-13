# Course 4 - Module 2: Linux CLI Commands & Log Processing

**Course**: Course 4: Tools of the Trade: Linux and SQL
**Module**: Module 2 — Shell Commands & Log Analysis
**Status**: ✅ Completed

---

## 📘 Course Overview
Module 2 covers reading file contents, filtering logs using `grep`, chaining commands with pipes (`|`), and using output redirection (`>`, `>>`) for log analysis.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. File Inspection Commands
- `cat file.txt`: Output entire file content to terminal stdout.
- `less log.txt`: Interactive paginated viewer for navigating large log files.
- `head -n 20 log.txt`: Print first 20 lines of a file.
- `tail -n 20 log.txt`: Print last 20 lines of a file (`tail -f` streams live log entries).

---

### 2. Filtering with `grep` & Command Pipelines
- `grep "PATTERN" file`: Search lines matching a pattern.
  - `grep -i "failed" /var/log/auth.log`: Case-insensitive search for failed logins.
  - `grep -v "cron" /var/log/syslog`: Invert match to exclude lines containing "cron".
  - `grep -r "10.0.0.1" /var/log/`: Search recursively across all logs in `/var/log/`.
- **I/O Redirection & Pipelines**:
  - `|` (Pipe): Feed output of left command into input of right command.
    Example: `cat /var/log/auth.log | grep "Failed password" | cut -d' ' -f11`
  - `>`: Overwrite command stdout into a file.
  - `>>`: Append command stdout to an existing file.

---

## 📝 Key Takeaways
- Mastery of `grep` and command piping allows analysts to extract actionable incident artifacts in seconds.
