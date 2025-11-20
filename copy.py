import sqlite3

conn = sqlite3.connect("example.db")
cursor = conn.cursor()

# Secure input handling
name = input("Enter a username: ")

# Parameterized (prepared) statement — prevents SQL injection
cursor.execute("SELECT * FROM users WHERE name = ?", (name,))

results = cursor.fetchall()

for row in results:
    print(row)

conn.close()
