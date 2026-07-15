import pandas as pd

from core.database import get_connection


def import_csv(csv_file):

    df = pd.read_csv(csv_file)

    conn = get_connection()

    cur = conn.cursor()

    inserted = 0

    for _, row in df.iterrows():

        cur.execute("""
    INSERT OR IGNORE INTO draws(
        draw_id,
        draw_date,
        n1,n2,n3,n4,n5,n6,
        special
    )
    VALUES(?,?,?,?,?,?,?,?,?)
""", (
    int(row["draw_id"]),
    row["draw_date"],

    int(row["n1"]),
    int(row["n2"]),
    int(row["n3"]),
    int(row["n4"]),
    int(row["n5"]),
    int(row["n6"]),

    int(row["special"])
))

        inserted += cur.rowcount

    conn.commit()
    conn.close()

    print(f"Inserted {inserted} new rows")
def import_draws(draws):

    conn = get_connection()

    cur = conn.cursor()

    inserted = 0

    for draw in draws:

        numbers = draw["numbers"]

        cur.execute("""
            INSERT OR IGNORE INTO draws(
                draw_id,
                draw_date,
                n1,n2,n3,n4,n5,n6,
                special
            )
            VALUES(?,?,?,?,?,?,?,?,?)
        """, (
            draw["draw_id"],
            draw["draw_date"],

            numbers[0],
            numbers[1],
            numbers[2],
            numbers[3],
            numbers[4],
            numbers[5],

            draw["special"]
        ))

        inserted += cur.rowcount

    conn.commit()

    conn.close()

    return inserted