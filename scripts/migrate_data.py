import sqlite3
import requests
import json
import time
import os

APP_ID = 'zwFalisI76gd3T4IuTx9t2jLISXrY614TgU93y9e'
REST_KEY = 'EiuNHergy8abzskja2mEalmcat4uD1hdPPV3eyib'

BASE_URL = "https://parseapi.back4app.com/classes"
HEADERS = {
    "X-Parse-Application-Id": APP_ID,
    "X-Parse-REST-API-Key": REST_KEY,
    "Content-Type": "application/json"
}

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'database', 'education.db')

def migrate():
    if not os.path.exists(DB_PATH):
        print(f"Error: Database not found at {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print("=== STARTING MIGRATION: SQLite -> Back4app ===")

    print("\n[1/3] Migrating Courses...")
    cursor.execute("SELECT id, title, description FROM courses")
    courses = cursor.fetchall()
    
    course_map = {} 

    for c in courses:
        sql_id, title, desc = c
        
        payload = {
            "title": title,
            "description": desc
        }
        
        try:
            r = requests.post(f"{BASE_URL}/courses", headers=HEADERS, json=payload)
            if r.status_code == 201:
                b4a_id = r.json()['objectId']
                course_map[sql_id] = b4a_id
                print(f"  + Course '{title}' uploaded. New ID: {b4a_id}")
            else:
                print(f"  X Error uploading course '{title}': {r.text}")
        except Exception as e:
            print(f"  X Network error: {e}")

    print("\n[2/3] Migrating Modules...")
    cursor.execute("SELECT id, course_id, title FROM modules")
    modules = cursor.fetchall()
    
    module_map = {}

    for m in modules:
        sql_id, sql_course_id, title = m
        
        parent_course_id = course_map.get(sql_course_id)
        
        if not parent_course_id:
            print(f"  - Skipped module '{title}' (Parent course not found)")
            continue
            
        payload = {
            "title": title,
            "course": {
                "__type": "Pointer",
                "className": "courses",
                "objectId": parent_course_id
            }
        }
        
        r = requests.post(f"{BASE_URL}/modules", headers=HEADERS, json=payload)
        if r.status_code == 201:
            b4a_id = r.json()['objectId']
            module_map[sql_id] = b4a_id
            print(f"  + Module '{title}' uploaded.")
        else:
            print(f"  X Error uploading module: {r.text}")

    print("\n[3/3] Migrating Lessons...")
    cursor.execute("SELECT id, module_id, title, lesson_type FROM lessons")
    lessons = cursor.fetchall()
    
    for l in lessons:
        sql_id, sql_module_id, title, l_type = l
        
        parent_module_id = module_map.get(sql_module_id)
        
        if not parent_module_id:
            continue
            
        payload = {
            "title": title,
            "lesson_type": l_type,
            "module": {
                "__type": "Pointer",
                "className": "modules",
                "objectId": parent_module_id
            }
        }
        
        r = requests.post(f"{BASE_URL}/lessons", headers=HEADERS, json=payload)
        if r.status_code == 201:
            print(f"  + Lesson '{title}' uploaded.")
        else:
            print(f"  X Error uploading lesson: {r.text}")

    print("\n=== MIGRATION COMPLETE ===")
    conn.close()

if __name__ == "__main__":
    migrate()