# Course 4 - Module 2: Linux CLI Commands & Log Processing

## 📌 Module Overview
Module 2 covers essential Bash commands for directory navigation, file manipulation, pipeline redirection, and text processing with `grep`.

---

## 🔑 Key Topics & Notes

### 1. Essential Navigation & File Commands
- `pwd`: Display current working directory path.
- `ls -la`: List all files including hidden files with detailed metadata (permissions, owner, size).
- `cd /path`: Change current directory.
- `mkdir` / `rmdir` / `rm -rf`: Directory creation and recursive removal.
- `cp source dest` / `mv source dest`: Copy and move/rename files.

### 2. File Viewing & Log Searching Commands
- `cat`: Output entire file content to terminal stdout.
- `less`: Paginated file reader for viewing large logs interactively.
- `head -n 20` / `tail -n 20`: Display top or bottom lines of a file (`tail -f` streams live log updates).
- `grep`: Filter lines matching regex or string patterns:
  - `grep "FAILED LOGIN" /var/log/auth.log`
  - `grep -i "admin" user_list.txt` (case-insensitive search)
  - `grep -r "192.168.1.50" /var/log/` (recursive search)

### 3. I/O Redirection & Pipes
- `|` (Pipe): Passes output of left command as input to right command (e.g., `cat /var/log/auth.log | grep "Failed"`).
- `>`: Overwrites command output into a file (`grep "Error" log.txt > errors.txt`).
- `>>`: Appends command output to an existing file.

---

## 💡 Key Takeaways
- Combining `grep`, pipes, and redirect operators enables rapid log parsing directly from the command line.
