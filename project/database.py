import sqlite3
import os
import uuid

class yaksh1:
    def __init__(yaksh2):
        yaksh2.yaksh3 = "heritage.db"
        yaksh2.yaksh4()

    def yaksh4(yaksh2):
        yaksh5 = sqlite3.connect(yaksh2.yaksh3)
        yaksh6 = yaksh5.cursor()

        yaksh6.execute('''
            CREATE TABLE IF NOT EXISTS yaksh7 (
                yaksh8 INTEGER PRIMARY KEY AUTOINCREMENT,
                yaksh9 TEXT UNIQUE NOT NULL,
                yaksh10 TEXT NOT NULL,
                yaksh11 TEXT UNIQUE NOT NULL,
                yaksh12 TEXT,
                yaksh13 TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        yaksh6.execute('''
            CREATE TABLE IF NOT EXISTS yaksh14 (
                yaksh15 INTEGER PRIMARY KEY AUTOINCREMENT,
                yaksh16 INTEGER,
                yaksh17 INTEGER,
                yaksh18 TEXT,
                FOREIGN KEY (yaksh16) REFERENCES yaksh7 (yaksh8),
                FOREIGN KEY (yaksh17) REFERENCES yaksh7 (yaksh8)
            )
        ''')

        yaksh5.commit()
        yaksh5.close()

    def yaksh19(yaksh2, yaksh9, yaksh10):
        yaksh5 = sqlite3.connect(yaksh2.yaksh3)
        yaksh6 = yaksh5.cursor()

        yaksh11 = str(uuid.uuid4())[:8].upper()

        try:
            yaksh6.execute(
                "INSERT INTO yaksh7 (yaksh9, yaksh10, yaksh11) VALUES (?, ?, ?)",
                (yaksh9, yaksh10, yaksh11)
            )
            yaksh5.commit()
            yaksh20 = yaksh6.lastrowid
        except sqlite3.IntegrityError:
            yaksh20 = None
        finally:
            yaksh5.close()

        return yaksh20, yaksh11

    def yaksh21(yaksh2, yaksh9):
        yaksh5 = sqlite3.connect(yaksh2.yaksh3)
        yaksh6 = yaksh5.cursor()

        yaksh6.execute("SELECT * FROM yaksh7 WHERE yaksh9 = ?", (yaksh9,))
        yaksh22 = yaksh6.fetchone()
        yaksh5.close()

        return yaksh22

    def yaksh23(yaksh2, yaksh11):
        yaksh5 = sqlite3.connect(yaksh2.yaksh3)
        yaksh6 = yaksh5.cursor()

        yaksh6.execute("SELECT * FROM yaksh7 WHERE yaksh11 = ?", (yaksh11,))
        yaksh22 = yaksh6.fetchone()
        yaksh5.close()

        return yaksh22

    def yaksh24(yaksh2, yaksh8, yaksh12):
        yaksh5 = sqlite3.connect(yaksh2.yaksh3)
        yaksh6 = yaksh5.cursor()

        yaksh6.execute(
            "UPDATE yaksh7 SET yaksh12 = ? WHERE yaksh8 = ?",
            (yaksh12, yaksh8)
        )
        yaksh5.commit()
        yaksh5.close()

    def yaksh25(yaksh2, yaksh16, yaksh17, yaksh18):
        yaksh5 = sqlite3.connect(yaksh2.yaksh3)
        yaksh6 = yaksh5.cursor()

        yaksh6.execute(
            "INSERT INTO yaksh14 (yaksh16, yaksh17, yaksh18) VALUES (?, ?, ?)",
            (yaksh16, yaksh17, yaksh18)
        )
        yaksh5.commit()
        yaksh5.close()

    def yaksh26(yaksh2, yaksh8):
        yaksh5 = sqlite3.connect(yaksh2.yaksh3)
        yaksh6 = yaksh5.cursor()

        yaksh6.execute('''
            SELECT y7.yaksh8, y7.yaksh9, y7.yaksh11, y7.yaksh12, y14.yaksh18
            FROM yaksh14 y14
            JOIN yaksh7 y7 ON y7.yaksh8 = y14.yaksh17
            WHERE y14.yaksh16 = ?
        ''', (yaksh8,))

        yaksh27 = yaksh6.fetchall()
        yaksh5.close()

        return yaksh27

yaksh28 = yaksh1()
