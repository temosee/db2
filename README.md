# Курсовой проект: Сравнительный анализ SQL vs BaaS (Back4app)

Сравнительный анализ подходов к разработке баз данных на примере предметной области **"Платформа для онлайн-образования"**.

## 📂 Структура проекта

Файлы в репозитории соответствуют пунктам задания:

### 1. Документация и Анализ
*   **[REPORT.md](REPORT.md)** — **Главный отчет**. Содержит описание предметной области, сравнительную таблицу и выводы (Пункт 3 и 5 задания).
*   **[screenshots/](screenshots/)** — Папка с ER-диаграммой, скриншотами структуры Back4app и результатами работы.

### 2. Реализация SQL (Классический подход)
*   **[schema.sql](schema.sql)** — DDL скрипт создания таблиц (3NF, индексы, внешние ключи).
*   **[insert_data.sql](insert_data.sql)** — Скрипт наполнения базы тестовыми данными.
*   **[queries.sql](queries.sql)** — 3-5 сложных SQL-запросов (бизнес-логика).
*   **[education.db](education.db)** — Готовый файл SQLite базы данных.

### 3. Реализация BaaS (Back4app)
*   **[cloud_code_examples.js](cloud_code_examples.js)** — Исходный код Cloud Code функций (аналог SQL-запросов на JS).
*   **[migrate_data.py](migrate_data.py)** — Скрипт миграции данных из локальной БД в облако.

### 4. Консольное приложение
*   **[compare_apps.py](compare_apps.py)** — Python-скрипт, демонстрирующий подключение к обоим источникам данных (SQL и API Back4app) и выводящий данные.

---

## 🚀 Как запустить

1.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Запустите сравнение:**
    ```bash
    python compare_apps.py
    ```
    *Скрипт выполнит запрос к локальной базе `education.db` и попытается подключиться к Back4app (требуются валидные ключи в коде).*

3.  **Пересоздание БД (опционально):**
    ```bash
    # Удалит старую базу и создаст новую с данными
    python run_project.py 
    ```

---

## 🛠 Технологии
*   **SQL:** SQLite (локально), Python `sqlite3`.
*   **BaaS:** Back4app (Parse Platform), REST API.
*   **Язык:** Python 3.9+.

---

## 📸 Скриншоты

### ER-диаграмма и структура классов
![ER Diagram](screenshots/mermaid-diagram.png)
*Структура базы данных*

![Back4app Classes](screenshots/classess_structure.png)
*Структура классов в Back4app*

### Данные и запросы
![Filled Data](screenshots/filled_data.png)
*Наполненные данные в интерфейсе Back4app*

![SQL Queries](screenshots/working_sql_quaries.png)
*Результаты выполнения SQL-запросов*

### Сравнение
![Comparison Output](screenshots/comparison.png)
*Результат работы консольного приложения сравнения*