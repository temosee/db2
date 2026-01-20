import sqlite3
import os

DB_NAME = "education.db"

def execute_sql_file(cursor, filename):
    print(f"--- Executing {filename} ---")
    with open(filename, 'r', encoding='utf-8') as f:
        sql_script = f.read()
    cursor.executescript(sql_script)
    print("Done.\n")

def run_queries(cursor):
    print("--- Running Business Logic Queries ---")
    with open('queries.sql', 'r', encoding='utf-8') as f:
        queries = f.read().split(';')
    
    for i, query in enumerate(queries):
        if not query.strip(): continue
        
        # Extract English description from SQL comments
        lines = query.strip().split('\n')
        description = lines[0].replace('-- ', '') if lines[0].startswith('--') else f"Query {i+1}"
        
        print(f"STEP: {description}")
        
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
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    execute_sql_file(cursor, 'schema.sql')
    if os.path.exists('insert_data.sql'):
        execute_sql_file(cursor, 'insert_data.sql')
    else:
        print("Error: insert_data.sql not found!")
        return
        
    run_queries(cursor)
    
    conn.commit()
    conn.close()
    print(f"DATABASE {DB_NAME} IS READY FOR REVIEW.")

if __name__ == "__main__":
    main()