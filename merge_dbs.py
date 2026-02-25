import sqlite3

def add_column_to_db():
    primary_db = 'database.sql'
    connection = sqlite3.connect(primary_db, detect_types=sqlite3.PARSE_DECLTYPES)
    cursor = connection.cursor()

    with connection:
        cursor.execute("""
                        ALTER TABLE dictionary
                        ADD COLUMN WEBLINK TEXT DEFAULT ''
                       """)

def merge_db():
    primary_db = 'database.sql'
    connection = sqlite3.connect(primary_db, detect_types=sqlite3.PARSE_DECLTYPES)
    cursor = connection.cursor()

    with connection:
        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS DICTIONARY (
                        ID INTEGER PRIMARY KEY AUTOINCREMENT,
                        WORD TEXT,
                        DEFINITION TEXT,
                        TYPE TEXT,
                        CREATED_AT TIMESTAMP DEFAULT (DATE ('now'))
                    )""")
        

    # Attach second database
    cursor.execute("ATTACH DATABASE 'database.sql' AS secondaryDB")

    # Merge data
    cursor.execute("""
        INSERT INTO DICTIONARY (WORD, DEFINITION, TYPE, CREATED_AT)
        SELECT WORD, DEFINITION, TYPE, CREATED_AT
        FROM secondaryDB.DICTIONARY
    """)

    connection.commit()
    connection.close()

if __name__ == '__main__':
    add_column_to_db()