import sqlite3

from db.db_con import get_connection

columns = ("age", "phone", "height")


def update_user_info(column, info, fio):
    if column not in columns:
        print("Такого столбца нет:", column)
        return
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                f"UPDATE student SET {column} = ? WHERE fio = ?",
                (info, fio),
            )
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite update_user_info", error)


def update_method(new_info, type_name, method_name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                UPDATE methods SET info_methods = ?
                WHERE name_methods = ?
                AND id_type = (SELECT id FROM data_types WHERE name = ?)
                """,
                (new_info, method_name, type_name),
            )
            con.commit()
        con.close()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite update_method", error)
