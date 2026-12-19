import sqlite3

from db.db_con import get_connection


def users_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("SELECT * FROM student ORDER BY fio").fetchall()
        con.close()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite users_select_all", error)
        return []


def user_select_one(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("SELECT * FROM student WHERE fio = ?", (fio,)).fetchone()
        con.close()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite user_select_one", error)


def ball_select(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute(
                """
                SELECT predmet.name, ball.result FROM ball
                JOIN predmet ON ball.id_predmet = predmet.id
                JOIN student ON ball.id_student = student.id
                WHERE student.fio = ?
                ORDER BY ball.id
                """,
                (fio,),
            ).fetchall()
        con.close()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite ball_select", error)
        return []


def predmet_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("SELECT * FROM predmet").fetchall()
        con.close()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite predmet_select_all", error)
        return []


def login_select_one(login):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("SELECT * FROM login_psw WHERE login = ?", (login,)).fetchone()
        con.close()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite login_select_one", error)


def type_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("SELECT * FROM data_types ORDER BY id").fetchall()
        con.close()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite type_select_all", error)
        return []


def method_select_all(type_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute(
                """
                SELECT methods.* FROM methods
                JOIN data_types ON methods.id_type = data_types.id
                WHERE data_types.name = ?
                ORDER BY methods.id
                """,
                (type_name,),
            ).fetchall()
        con.close()
        return res
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite method_select_all", error)
        return []


def method_info_select(type_name, method_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute(
                """
                SELECT methods.info_methods FROM methods
                JOIN data_types ON methods.id_type = data_types.id
                WHERE data_types.name = ? AND methods.name_methods = ?
                """,
                (type_name, method_name),
            ).fetchone()
        con.close()
        return res["info_methods"]
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite method_info_select", error)
        return ""
