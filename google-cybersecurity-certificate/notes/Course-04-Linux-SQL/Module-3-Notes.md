# Course 4 - Module 3: Linux File Permissions & Access Control

## 📌 Module Overview
Module 3 covers Linux access control principles, file permission bits, user/group structures, and permission modification commands (`chmod` and `chown`).

---

## 🔑 Key Topics & Notes

### 1. Permission Matrix & User Classes
Each file/directory has permissions split across three user classes:
- **User (`u`)**: File owner.
- **Group (`g`)**: Group members assigned to the file.
- **Other (`o`)**: World / all other system users.

### 2. Permission Bit Values
- **Read (`r` / `4`)**: File read access / Directory file listing.
- **Write (`w` / `2`)**: File modification / Directory file creation and deletion.
- **Execute (`x` / `1`)**: Script/binary execution / Directory navigation (`cd`).

Example permission string: `-rwxr-xr--`
- Owner (`rwx` = 7): Read, Write, Execute
- Group (`r-x` = 5): Read, Execute
- Other (`r--` = 4): Read-only

### 3. Permission Modification Commands
- **Symbolic Mode**: `chmod u+x script.sh`, `chmod g-w file.txt`, `chmod o=r document.pdf`.
- **Absolute / Octal Mode**: `chmod 755 script.sh`, `chmod 600 private_key.pem`.
- **Ownership**: `chown username:groupname file.txt`.

---

## 💡 Key Takeaways
- Overly permissive file permissions (e.g., `chmod 777`) create critical security vulnerabilities.
