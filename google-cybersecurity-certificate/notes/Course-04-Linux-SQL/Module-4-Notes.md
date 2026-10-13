# Course 4 - Module 4: SQL Database Queries, Filtering, and Joins

## 📌 Module Overview
Module 4 introduces Structured Query Language (SQL), relational database querying, row filtering techniques, and table join operations for security data extraction.

---

## 🔑 Key Topics & Notes

### 1. Basic SQL Syntax & Selection
- `SELECT column1, column2 FROM table_name;`
- `SELECT * FROM log_events;` (Select all columns)

### 2. Filtering Rows with `WHERE`
- Comparison operators: `=`, `>`, `<`, `>=`, `<=`, `<>` (not equal).
- Boolean logic: `AND`, `OR`, `NOT`.
- Pattern matching: `LIKE` with wildcards (`%` matches 0 or more characters, `_` matches single character).
  - Example: `SELECT * FROM employees WHERE email LIKE '%@company.com';`
- Set inclusion: `IN ('admin', 'root', 'superuser')`.
- Range selection: `BETWEEN '2023-01-01' AND '2023-01-31'`.

### 3. Table Joins
- `INNER JOIN`: Returns records with matching keys in both tables.
- Query example correlating user logins with employee machine records:
  ```sql
  SELECT log_events.time, log_events.ip, employees.username, employees.department
  FROM log_events
  INNER JOIN employees ON log_events.user_id = employees.user_id
  WHERE log_events.status = 'FAILED';
  ```

---

## 💡 Key Takeaways
- SQL skills allow analysts to extract, correlate, and isolate security indicators from enterprise relational databases.
