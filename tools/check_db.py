from core.database import get_connection

conn = get_connection()

cur = conn.cursor()

cur.execute("SELECT COUNT(*) FROM draws")

count = cur.fetchone()[0]

print("Rows:", count)

conn.close()