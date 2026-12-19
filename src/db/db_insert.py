import sqlite3

from db.db_con import get_connection
from db.db_select import users_select_all
from evaluations import dict_group
from method_type import data_types
from login_psw import data


def user_insert(fio, age, phone, height):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO student (fio, age, phone, height) VALUES (?, ?, ?, ?)""",
                (fio, age, phone, height),
            )
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def login_insert(login, psw, role, fio=None):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                INSERT INTO login_psw (
                    login, psw, role, id_student) VALUES (?, ?, ?,
                    (select id from student where fio = ?)
                )
                """,
                (login, psw, role, fio),
            )
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def predmet_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT OR IGNORE INTO predmet (name) VALUES (?)""",
                (name,),
            )
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def ball_insert(result, predmet_name, fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                INSERT INTO ball (
                    result, id_predmet, id_student) VALUES (?,
                    (select id from predmet where name = ?),
                    (select id from student where fio = ?)
                )
                """,
                (result, predmet_name, fio),
            )
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def type_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute("""INSERT OR IGNORE INTO data_types (name) VALUES (?)""", (name,))
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def method_insert(name_method, info_method, type_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                INSERT INTO methods (
                    name_methods, info_methods, id_type) VALUES (?, ?,
                    (select id from data_types where name = ?)
                )
                """,
                (name_method, info_method, type_name),
            )
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


if __name__=='__main__':
    if not users_select_all():
        for name, value in dict_group.items():
            user_insert(name, value["возраст"], value["телефон"], value["рост"])
            login_insert(name, value["телефон"], "user", name)
            for predmet, balls in value["оценки"].items():
                predmet_insert(predmet)
                for b in balls:
                    ball_insert(b, predmet, name)

        for value in data.values():
            login_insert(value["login"], value["psw"], value["role"])

        for type_name, methods in data_types.items():
            type_insert(type_name)
            for method_name, info in methods.items():
                method_insert(method_name, info, type_name)
