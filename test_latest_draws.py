from core.database import get_connection

conn = get_connection()

cur = conn.cursor()

cur.execute("""
    SELECT
        draw_id,
        draw_date,
        n1,n2,n3,n4,n5,n6,
        special
    FROM draws
    ORDER BY draw_id DESC
    LIMIT 10
""")

rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()