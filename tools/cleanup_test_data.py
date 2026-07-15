from core.database import get_connection

conn = get_connection()

cur = conn.cursor()

cur.execute("""
    DELETE FROM draws
    WHERE draw_id >= 2000
""")

print(
    "Deleted:",
    cur.rowcount
)

conn.commit()

conn.close()