import sqlite3
import os

DB_PATH = os.path.join("database", "education.db")
SCHEMA_PATH = os.path.join("database", "schema.sql")
INSERT_DATA_PATH = os.path.join("database", "insert_data.sql")
QUERIES_PATH = os.path.join("database", "queries.sql")

def execute_sql_file(cursor, filename):
    print(f"--- Executing {filename} ---")
    if not os.path.exists(filename):
        print(f"Error: {filename} not found.")
        return
        
    with open(filename, 'r', encoding='utf-8') as f:
        sql_script = f.read()
    cursor.executescript(sql_script)
    print("Done.\n")

def run_queries(cursor):
    print("--- Running Business Logic Queries ---")
    if not os.path.exists(QUERIES_PATH):
        print(f"Error: {QUERIES_PATH} not found.")
        return

    with open(QUERIES_PATH, 'r', encoding='utf-8') as f:
        queries = f.read().split(';')
    
    for i, query in enumerate(queries):
        if not query.strip(): continue
        
        print(f"STEP: Query {i+1}")
        
        try:
            cursor.execute(query)
            rows = cursor.fetchall()
            
            if cursor.description:
                col_names = [description[0] for description in cursor.description]
                print(f"Columns: {' | '.join(col_names)}")
                print("-" * 30)
                
                if not rows:
                    print("(No results found)")
                else:
                    for row in rows[:5]:
                        print(row)
                    if len(rows) > 5:
                        print(f"... and {len(rows)-5} more rows.")
            print("\n")
        except sqlite3.Error as e:
            print(f"SQL Error: {e}\n")

def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    execute_sql_file(cursor, SCHEMA_PATH)
    execute_sql_file(cursor, INSERT_DATA_PATH)
        
    run_queries(cursor)
    
    conn.commit()
    conn.close()
    print(f"DATABASE {DB_PATH} IS READY FOR REVIEW.")

if __name__ == "__main__":
    main()
