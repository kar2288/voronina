from db.db_con import get_connection


def users():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS student
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        fio TEXT NOT NULL UNIQUE,
        age INTEGER NOT NULL,
        phone TEXT NOT NULL,
        height INTEGER NOT NULL)
        """)
        con.commit()

def predmets():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS predmet
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE)
        """)
        con.commit()

def balls():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS ball
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        result INTEGER NOT NULL,
        id_predmet INTEGER NOT NULL,
        id_student INTEGER NOT NULL,
        FOREIGN KEY (id_predmet) REFERENCES predmet(id),
        FOREIGN KEY (id_student) REFERENCES student(id))
        """)
        con.commit()

def login():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS login_psw(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login TEXT NOT NULL UNIQUE,
        psw TEXT NOT NULL,
        role TEXT NOT NULL,
        id_student INTEGER,
        FOREIGN KEY (id_student) REFERENCES student(id))
        """)
        con.commit()

def types():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS data_types
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE)
        """)
        con.commit()

def methods():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS methods
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name_methods TEXT NOT NULL,
        info_methods TEXT NOT NULL,
        id_type INTEGER NOT NULL,
        FOREIGN KEY (id_type) REFERENCES data_types (id))
        """)
        con.commit()

if __name__=='__main__':

    users()
    predmets()
    balls()
    login()
    types()
    methods()
