import sqlite3
import requests
import json

# Конфигурация Back4app
APP_ID = 'zwFalisI76gd3T4IuTx9t2jLISXrY614TgU93y9e'
REST_KEY = 'EiuNHergy8abzskja2mEalmcat4uD1hdPPV3eyib'

def test_sql():
    print("--- Testing Local SQL (SQLite) ---")
    try:
        conn = sqlite3.connect('education.db')
        cursor = conn.cursor()
        cursor.execute("SELECT title FROM courses LIMIT 3")
        rows = cursor.fetchall()
        for row in rows:
            print(f"Local SQL Course: {row[0]}")
        conn.close()
    except Exception as e:
        print(f"SQL Error: {e}")
    print("Done.\n")

def test_back4app():
    print("--- Testing BaaS (Back4app) ---")
    url = "https://parseapi.back4app.com/classes/courses"
    headers = {
        "X-Parse-Application-Id": APP_ID,
        "X-Parse-REST-API-Key": REST_KEY
    }
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            results = response.json().get('results', [])
            if not results:
                print("Connection OK, but no data found in Courses class.")
                print("Hint: Add at least one row in Back4app dashboard!")
            for item in results:
                print(f"Back4app Course: {item.get('title')}")
        else:
            print(f"BaaS Error: Status {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"Network Error: {e}")
    print("Done.\n")

if __name__ == "__main__":
    print("=== DATABASE COMPARISON TOOL ===\n")
    test_sql()
    test_back4app()
