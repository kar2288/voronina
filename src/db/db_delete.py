import sqlite3

from db.db_con import get_connection


def delete_ball(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                DELETE FROM ball
                WHERE id_student = (SELECT id FROM student WHERE fio = ?)
                """,
                (fio,),
            )
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite delete_ball", error)
