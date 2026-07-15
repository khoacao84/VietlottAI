from core.database import get_connection


def row_to_dict(row):

    return {
        "id": row[0],
        "draw_id": row[1],
        "draw_date": row[2],
        "numbers": [
            row[3],
            row[4],
            row[5],
            row[6],
            row[7],
            row[8]
        ],
        "special": row[9]
    }


def count_draws():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT COUNT(*) FROM draws"
    )

    count = cur.fetchone()[0]

    conn.close()

    return count


def latest_draw_id():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT MAX(draw_id)
        FROM draws
    """)

    value = cur.fetchone()[0]

    conn.close()

    if value is None:
        return 0

    return int(value)


def draw_exists(draw_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT 1
        FROM draws
        WHERE draw_id = ?
        LIMIT 1
    """, (draw_id,))

    exists = cur.fetchone() is not None

    conn.close()

    return exists


def get_all_draws():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            n1, n2, n3, n4, n5, n6
        FROM draws
        ORDER BY draw_date DESC
    """)

    rows = cur.fetchall()

    conn.close()

    return [list(row) for row in rows]


def get_latest_draw():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM draws
        ORDER BY draw_id DESC
        LIMIT 1
    """)

    row = cur.fetchone()

    conn.close()

    return row_to_dict(row)


def get_draw_by_id(draw_id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM draws
        WHERE draw_id = ?
    """, (draw_id,))

    row = cur.fetchone()

    conn.close()

    return row_to_dict(row)


def get_all_draw_objects_desc():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM draws
        ORDER BY draw_id DESC
    """)

    rows = cur.fetchall()

    conn.close()

    return [
        row_to_dict(row)
        for row in rows
    ]


def get_all_draw_objects():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM draws
        ORDER BY draw_id ASC
    """)

    rows = cur.fetchall()

    conn.close()

    return [
        row_to_dict(row)
        for row in rows
    ]