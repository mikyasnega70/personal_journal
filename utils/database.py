from datetime import datetime
from .database_connection import Databaseconn

file = 'data.db'

def create():
    with Databaseconn(file) as connection:
        cursor = connection.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS journal(
            title TEXT UNIQUE,
            content TEXT,
            date TEXT,
            mark INT NULL DEFAULT 0
                      )
""")

def add_note():
    title = input("Enter note title: ").lower()
    content = input("Enter your journal:").lower()
    date = datetime.now().strftime('%d-%m-%Y')
    with Databaseconn(file) as connection:
        cursor = connection.cursor()
        cursor.execute('''
        INSERT INTO journal (title, content, date)
        VALUES(?,?,?)
''',(title, content, date,))

def list_note():
    with Databaseconn(file) as connection:
        cursor = connection.cursor()
        cursor.execute('''
        SELECT * FROM journal
''')
        for a in cursor.fetchall():
            title, notes, date_added, mark_imp = a
            mark =  mark_imp != 0
            print("Title:", title)
            print("Notes:", notes)
            print("Date added:", date_added)
            print("mark important:", mark)
            print('--------------------')

def edit_note():
    choice = input('which do you want to update (title, content)').lower()
    with Databaseconn(file) as connection:
        cursor = connection.cursor()
        if choice == 'title':
            title = input('Enter note title:')
            new_title = input('Enter new title:')
            cursor.execute('''
                UPDATE journal SET title = ? WHERE title = ?
            ''', (new_title, title))
        
        elif choice == 'content':
            title = input('Enter note title:')
            content = input('edit content of note:')
            cursor.execute('''
                UPDATE journal SET content = ? WHERE title = ?
            ''', (content, title))

def delete_note():
    title = input('Enter note title you want to delete:').lower()
    with Databaseconn(file) as connection:
        cursor = connection.cursor()
        cursor.execute('''
            DELETE FROM journal WHERE title = ?''', (title,))

def mark_note():
    title = input('Enter note title you want to mark as important:').lower()
    with Databaseconn(file) as connection:
        cursor = connection.cursor()
        cursor.execute('''
            UPDATE journal SET mark = ? WHERE title = ?
        ''',(1, title))