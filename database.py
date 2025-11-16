from sqlite3 import *
# try:
#     con = connect('datadb.db')
#     table = '''CREATE TABLE IF NOT EXISTS users (
#         user_id INTEGER,
#         username TEXT,
#         full_name TEXT NOT NULL,
#         searches TEXT NOT NULL);'''
#     con.execute(table)
#     con.commit()
#     print('table created')
# except (Exception, Error) as error:
#     print("Error while connecting to sqlite", error)
# finally:
#     if con:
#         con.close()
#         print("The SQLite connection is closed")


def save_user_data(user_id, username, full_name, searches):
    try:
        con = connect('datadb.db')
        con.execute('''
        INSERT INTO users (user_id, username, full_name, searches)
        VALUES (?, ?, ?, ?)
        ''', (user_id, username, full_name, searches))
        con.commit()
    except (Exception, Error) as error:
        print("Error while connecting to sqlite", error)
    finally:
        if con:
            con.close()
            print("The SQLite connection is closed")
            
import sqlite3

def get_searches(user_id):
    try:
        con = sqlite3.connect('datadb.db')
        cur = con.cursor()
        
        cur.execute('SELECT searches FROM users WHERE user_id = ?', (user_id,))
        
        result = cur.fetchall()
        
        return result
    except sqlite3.Error as e:
        print(f"Error: {e}")
        return None
    finally:
        if con:
            con.close()
