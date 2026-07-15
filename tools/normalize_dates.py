from datetime import datetime

from core.database import get_connection


conn = get_connection()

cur = conn.cursor()

cur.execute("""
    SELECT
        id,
        draw_date
    FROM draws
""")

rows = cur.fetchall()

updated = 0

for row_id, draw_date in rows:

    if "/" not in draw_date:
        continue

    new_date = datetime.strptime(
        draw_date,
        "%d/%m/%Y"
    ).strftime(
        "%Y-%m-%d"
    )

    cur.execute("""
        UPDATE draws
        SET draw_date = ?
        WHERE id = ?
    """, (
        new_date,
        row_id
    ))

    updated += 1

conn.commit()

conn.close()

print(
    f"Updated {updated} rows"
)