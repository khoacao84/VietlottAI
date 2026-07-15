from core.database import get_connection

conn = get_connection()

cur = conn.cursor()

cur.execute("""
    SELECT draw_id, draw_date
    FROM draws
    ORDER BY draw_id DESC
    LIMIT 20
""")

for row in cur.fetchall():
    print(row)

conn.close()