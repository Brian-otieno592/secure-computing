# Course 4 - Module 4: SQL Database Queries, Filtering, and Joins

**Course**: Course 4: Tools of the Trade: Linux and SQL
**Module**: Module 4 — Relational Databases & SQL Queries
**Status**: ✅ Completed

---

## 📘 Course Overview
Module 4 introduces relational database management systems (RDBMS), SQL query execution, conditional filtering with `WHERE`, wildcard searches (`LIKE`), and multi-table joins.

---

## 🔑 Key Concepts & Deep-Dive Notes

### 1. SQL Querying & Selection
- `SELECT column_a, column_b FROM table_name;`
- `SELECT * FROM log_events;`

---

### 2. Filtering with `WHERE` & Operators
- **Comparison**: `=`, `>`, `<`, `>=`, `<=`, `<>`.
- **Logical**: `AND`, `OR`, `NOT`.
- **Pattern Matching (`LIKE`)**:
  - `%`: Wildcard for zero or more characters.
  - `_`: Wildcard for exactly one character.
  - Example: `SELECT * FROM employees WHERE email LIKE '%@security.org';`
- **Lists & Ranges**:
  - `IN ('admin', 'root', 'analyst')`
  - `BETWEEN '2023-01-01' AND '2023-01-31'`

---

### 3. Joining Tables across Foreign Keys
- Query example correlating login attempt records with user database tables:
```sql
SELECT
    logins.login_time,
    logins.ip_address,
    employees.username,
    employees.department
FROM logins
INNER JOIN employees ON logins.employee_id = employees.employee_id
WHERE logins.status = 'FAILED' AND logins.ip_address LIKE '10.0.%';
```

---

## 📝 Key Takeaways
- SQL enables security analysts to filter, join, and analyze million-row event databases effectively.
