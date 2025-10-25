import sqlite3

class Databaseconn:
    def __init__(self, file):
        self.file = file
        self.conn = None
    
    def __enter__(self):
        self.conn = sqlite3.connect(self.file)
        return self.conn
    
    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type or exc_value or traceback:
            self.conn.close()
        else:
            self.conn.commit()
            self.conn.close()