import sqlite3
import os

db_path = os.path.join('instance', 'school.db')
if not os.path.exists(db_path):
    print(f"DB not found at {db_path}, trying school.db")
    db_path = 'school.db'

print(f"Connecting to {db_path}")
conn = sqlite3.connect(db_path)
c = conn.cursor()
try:
    c.execute("ALTER TABLE profile ADD COLUMN google_maps_embed TEXT")
    conn.commit()
    print("Column google_maps_embed added to profile table.")
except sqlite3.OperationalError as e:
    print(f"Error: {e}")
finally:
    conn.close()
