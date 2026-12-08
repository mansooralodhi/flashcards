import sqlite3

# todo:
#   1. merge two tables in different database files


def add_column_to_db():
    primary_db = 'database.sql'
    connection = sqlite3.connect(primary_db, detect_types=sqlite3.PARSE_DECLTYPES)
    cursor = connection.cursor()
    with connection:
        cursor.execute("""
                        ALTER TABLE dictionary
                        ADD COLUMN WEBLINK TEXT DEFAULT ''
                       """)

def left_outer_joint():
    left_db = 'backups/2026-02-26_01-36-57.sql'
    right_db = 'backups/database.sql'

    connection = sqlite3.connect(left_db)
    cursor = connection.cursor()
    
    # cursor.execute(f"ATTACH DATABASE '{right_db}' AS db2")

    cursor.execute(f"""
                    SELECT {left_db}.word
                    FROM {left_db} 
                    LEFT OUTER JOIN {right_db}
                    ON {left_db}.id = {right_db}.id
                """)

    rows = cursor.fetchall()
    print(rows)

def full_join():
    pass

def merge_dbs():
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
    left_outer_joint()