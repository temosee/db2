import sqlite3
import requests
import json
import time

# Конфигурация (твои ключи)
APP_ID = 'zwFalisI76gd3T4IuTx9t2jLISXrY614TgU93y9e'
REST_KEY = 'EiuNHergy8abzskja2mEalmcat4uD1hdPPV3eyib'

BASE_URL = "https://parseapi.back4app.com/classes"
HEADERS = {
    "X-Parse-Application-Id": APP_ID,
    "X-Parse-REST-API-Key": REST_KEY,
    "Content-Type": "application/json"
}

def migrate():
    conn = sqlite3.connect('education.db')
    cursor = conn.cursor()
    
    print("=== STARTING MIGRATION: SQLite -> Back4app ===")

    # 1. Переносим КУРСЫ
    print("\n[1/3] Migrating Courses...")
    cursor.execute("SELECT id, title, description FROM courses")
    courses = cursor.fetchall()
    
    # Словарь для маппинга: Старый ID (SQLite) -> Новый ID (Back4app)
    course_map = {} 

    for c in courses:
        sql_id, title, desc = c
        
        # Отправляем в Back4app
        payload = {
            "title": title,
            "description": desc
        }
        
        try:
            # Пробуем отправить в класс 'courses' (маленькими буквами)
            r = requests.post(f"{BASE_URL}/courses", headers=HEADERS, json=payload)
            if r.status_code == 201:
                b4a_id = r.json()['objectId']
                course_map[sql_id] = b4a_id
                print(f"  + Course '{title}' uploaded. New ID: {b4a_id}")
            else:
                print(f"  X Error uploading course '{title}': {r.text}")
        except Exception as e:
            print(f"  X Network error: {e}")

    # 2. Переносим МОДУЛИ
    print("\n[2/3] Migrating Modules...")
    cursor.execute("SELECT id, course_id, title FROM modules")
    modules = cursor.fetchall()
    
    module_map = {}

    for m in modules:
        sql_id, sql_course_id, title = m
        
        # Находим ID родительского курса в Back4app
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

    # 3. Переносим УРОКИ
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
            # Если класс lessons не создан или ошибка
            print(f"  X Error uploading lesson: {r.text}")

    print("\n=== MIGRATION COMPLETE ===")
    conn.close()

if __name__ == "__main__":
    migrate()
