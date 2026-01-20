# Курсовой проект: Сравнительный анализ SQL vs BaaS (Back4app)

Сравнительный анализ подходов к разработке баз данных на примере предметной области **"Платформа для онлайн-образования"**.

## 📂 Структура проекта

Файлы в репозитории организованы по категориям:

### 1. Документация и Анализ
*   **[docs/REPORT.md](docs/REPORT.md)** — **Главный отчет**. Содержит описание предметной области, сравнительную таблицу и выводы.
*   **[docs/тз.txt](docs/тз.txt)** — Исходное техническое задание.
*   **[screenshots/](screenshots/)** — Папка с ER-диаграммой, скриншотами структуры Back4app и результатами работы.

### 2. Реализация SQL (Классический подход)
*   **[database/schema.sql](database/schema.sql)** — DDL скрипт создания таблиц (3NF, индексы, внешние ключи).
*   **[database/queries.sql](database/queries.sql)** — Сложные SQL-запросы (бизнес-логика).
*   **[database/insert_data.sql](database/insert_data.sql)** — Скрипт наполнения базы тестовыми данными.
*   **[database/education.db](database/education.db)** — Готовый файл SQLite базы данных.

### 3. Реализация BaaS (Back4app)
*   **[cloud/cloud_code_examples.js](cloud/cloud_code_examples.js)** — Исходный код Cloud Code функций.
*   **[scripts/migrate_data.py](scripts/migrate_data.py)** — Скрипт миграции данных в облако.

### 4. Вспомогательные скрипты
*   **[scripts/generate_data.py](scripts/generate_data.py)** — Генератор тестовых данных.
*   **[scripts/compare_apps.py](scripts/compare_apps.py)** — Демонстрация подключения к обоим источникам данных.
*   **[run_project.py](run_project.py)** — Главный скрипт для сборки и проверки SQL-части проекта.

---

## 🚀 Как запустить

1.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Запустите основную проверку SQL:**
    ```bash
    python run_project.py
    ```

3.  **Запустите сравнение SQL и Back4app:**
    ```bash
    python scripts/compare_apps.py
    ```

---

## 🛠 Технологии
*   **SQL:** SQLite, Python `sqlite3`.
*   **BaaS:** Back4app (Parse Platform), REST API.
*   **Data Generation:** Faker library.
