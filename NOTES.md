# SQL Notes

## What is SQL?

~SQL stands for Structured Query Language.

~SQL is used to communicate with relational databases.

~SQL can create, read, update and delete data.

---

## SQL Syntax

~SQL keywords are not case-sensitive.

~It is common practice to write SQL keywords in uppercase.

Ex.

```sql
SELECT * FROM tasks;
```

---

## SELECT

Used to retrieve data from a table.

Syntax

```sql
SELECT column_name
FROM table_name;
```

Ex.

```sql
SELECT * FROM tasks;
```

---

## SELECT DISTINCT

Returns only unique values.

Ex.

```sql
SELECT DISTINCT completed
FROM tasks;
```

---

## WHERE

Filters records.

Ex.

```sql
SELECT *
FROM tasks
WHERE completed = 0;
```

---

## AND

Both conditions must be true.

Ex.

```sql
SELECT *
FROM tasks
WHERE completed = 0
AND id = 1;
```

---

## OR

One of the conditions must be true.

Ex.

```sql
SELECT *
FROM tasks
WHERE id = 1
OR id = 2;
```

---

## NOT

Reverses a condition.

Ex.

```sql
SELECT *
FROM tasks
WHERE NOT completed = 1;
```

---

## ORDER BY

Sorts results.

Ascending

```sql
SELECT *
FROM tasks
ORDER BY title ASC;
```

Descending

```sql
SELECT *
FROM tasks
ORDER BY id DESC;
```

---

## INSERT INTO

Adds new records.

Ex.

```sql
INSERT INTO tasks(title, completed)
VALUES("Study SQL", 0);
```

---

## UPDATE

Changes existing records.

Ex.

```sql
UPDATE tasks
SET completed = 1
WHERE id = 1;
```

---

## DELETE

Deletes records.

Ex.

```sql
DELETE FROM tasks
WHERE id = 1;
```

---

## Python SQLite Notes

Connect to the database - >sqlite3.connect("tasks.db")

Execute SQL -> cursor.execute()

Retrieve one row -> cursor.fetchone()

Retrieve all rows -> cursor.fetchall()

Save changes -> connection.commit()

Close the connection -> connection.close()

---

## SQL Injection

To prevent it 

```python
cursor.execute(f"SELECT * FROM tasks WHERE id={task_id}")
```

Do this instead

```python
cursor.execute(
    "SELECT * FROM tasks WHERE id=?",
    (task_id,)
)
```
