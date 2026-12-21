import sqlite3

connection = sqlite3.connect("lab.db")

connection.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

connection.execute("""
INSERT INTO users (name, email)
SELECT 'admin', 'admin@example.com'
WHERE NOT EXISTS (
    SELECT 1 FROM users WHERE name = 'admin'
)
""")

connection.execute("""
INSERT INTO users (name, email)
SELECT 'sharrif', 'sharrif@example.com'
WHERE NOT EXISTS (
    SELECT 1 FROM users WHERE name = 'sharrif'
)
""")

connection.commit()
connection.close()

print("Database created successfully!")
print("Sample users inserted.")
