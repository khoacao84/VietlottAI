from core.database import get_connection


def main():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM draws")
    print("COUNT:", cur.fetchone()[0])

    print()

    cur.execute("""
        SELECT MIN(draw_id), MAX(draw_id)
        FROM draws
    """)
    print("MIN/MAX:", cur.fetchone())

    print()

    cur.execute("""
        SELECT draw_id
        FROM draws
        ORDER BY draw_id
        LIMIT 20
    """)

    print("FIRST 20:")
    for row in cur.fetchall():
        print(row[0])

    print()

    cur.execute("""
        SELECT draw_id
        FROM draws
        ORDER BY draw_id DESC
        LIMIT 20
    """)

    print("LAST 20:")
    for row in cur.fetchall():
        print(row[0])

    conn.close()


if __name__ == "__main__":
    main()