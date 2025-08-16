import sqlite3

# Connect / Create DB
conn = sqlite3.connect("vahan.db")
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS category_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE,
    category TEXT,
    registrations INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS manufacturer_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date DATE,
    manufacturer TEXT,
    registrations INTEGER
)
""")

conn.commit()
conn.close()
print("✅ Database and tables created successfully!")
