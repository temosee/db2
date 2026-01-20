import random
import os
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

NUM_TEACHERS = 10
NUM_STUDENTS = 50
NUM_COURSES = 5
MODULES_PER_COURSE = 3
LESSONS_PER_MODULE = 5

output_dir = os.path.join(os.path.dirname(__file__), '..', 'database')
output_file = os.path.join(output_dir, "insert_data.sql")
sql_statements = []

def escape_str(s):
    return s.replace("'", "''")

teachers = []
students = []

for _ in range(NUM_TEACHERS):
    name = escape_str(fake.name())
    email = fake.unique.email()
    sql_statements.append(f"INSERT INTO users (name, email, role) VALUES ('{name}', '{email}', 'teacher');")
    teachers.append(email)

for _ in range(NUM_STUDENTS):
    name = escape_str(fake.name())
    email = fake.unique.email()
    sql_statements.append(f"INSERT INTO users (name, email, role) VALUES ('{name}', '{email}', 'student');")
    students.append(email)

teacher_ids = list(range(1, NUM_TEACHERS + 1))
student_ids = list(range(NUM_TEACHERS + 1, NUM_TEACHERS + NUM_STUDENTS + 1))

course_ids = []
lessson_ids = []
homework_map = {}

current_course_id = 1
current_module_id = 1
current_lesson_id = 1
current_homework_id = 1

for _ in range(NUM_COURSES):
    t_id = random.choice(teacher_ids)
    title = escape_str(fake.catch_phrase())
    desc = escape_str(fake.text(max_nb_chars=100))
    sql_statements.append(f"INSERT INTO courses (title, description, teacher_id) VALUES ('{title}', '{desc}', {t_id});")
    course_ids.append(current_course_id)
    
    for m_i in range(MODULES_PER_COURSE):
        m_title = f"Module {m_i+1}: {escape_str(fake.word().title())}"
        sql_statements.append(f"INSERT INTO modules (course_id, title, sort_order) VALUES ({current_course_id}, '{m_title}', {m_i+1});")
        
        for l_i in range(LESSONS_PER_MODULE):
            l_title = f"Lesson {l_i+1}: {escape_str(fake.sentence(nb_words=3))}"
            l_type = random.choice(['video', 'text', 'test'])
            content = fake.url()
            sql_statements.append(f"INSERT INTO lessons (module_id, title, lesson_type, content_url, sort_order) VALUES ({current_module_id}, '{l_title}', '{l_type}', '{content}', {l_i+1});")
            
            if random.random() > 0.5:
                hw_title = f"HW for {l_title}"
                hw_desc = escape_str(fake.text(max_nb_chars=50))
                sql_statements.append(f"INSERT INTO homeworks (lesson_id, title, description) VALUES ({current_lesson_id}, '{hw_title}', '{hw_desc}');")
                homework_map[current_lesson_id] = current_homework_id
                current_homework_id += 1
            
            lesson_ids.append(current_lesson_id)
            current_lesson_id += 1
        
        current_module_id += 1
    current_course_id += 1

for s_id in student_ids:
    enrolled_courses = random.sample(course_ids, k=random.randint(1, 3))
    for c_id in enrolled_courses:
        sql_statements.append(f"INSERT INTO enrollments (student_id, course_id) VALUES ({s_id}, {c_id});")

submissions_sql = []
reviews_sql = []
current_submission_id = 1

valid_homework_ids = list(range(1, current_homework_id))

for _ in range(300):
    if not valid_homework_ids: break
    
    s_id = random.choice(student_ids)
    hw_id = random.choice(valid_homework_ids)
    
    sub_date = fake.date_time_between(start_date='-1y', end_date='now')
    content = fake.file_name(extension='pdf')
    submissions_sql.append(f"INSERT INTO submissions (homework_id, student_id, submission_content, attempt_number, submitted_at) VALUES ({hw_id}, {s_id}, '{content}', 1, '{sub_date}');")
    
    sub_id = current_submission_id
    current_submission_id += 1
    
    t_id = random.choice(teacher_ids)
    review_date = sub_date + timedelta(days=random.randint(1, 5))
    
    if random.random() > 0.3:
        status = 'approved'
        grade = random.randint(60, 100)
        comment = "Good job!"
        reviews_sql.append(f"INSERT INTO reviews (submission_id, teacher_id, comment, grade, status, reviewed_at) VALUES ({sub_id}, {t_id}, '{comment}', {grade}, '{status}', '{review_date}');")
    else:
        status = 'rejected'
        grade = random.randint(20, 50)
        comment = "Please fix errors."
        reviews_sql.append(f"INSERT INTO reviews (submission_id, teacher_id, comment, grade, status, reviewed_at) VALUES ({sub_id}, {t_id}, '{comment}', {grade}, '{status}', '{review_date}');")
        
        sub_date_2 = review_date + timedelta(days=random.randint(1, 3))
        submissions_sql.append(f"INSERT INTO submissions (homework_id, student_id, submission_content, attempt_number, submitted_at) VALUES ({hw_id}, {s_id}, 'fixed_{content}', 2, '{sub_date_2}');")
        sub_id_2 = current_submission_id
        current_submission_id += 1
        
        review_date_2 = sub_date_2 + timedelta(days=1)
        reviews_sql.append(f"INSERT INTO reviews (submission_id, teacher_id, comment, grade, status, reviewed_at) VALUES ({sub_id_2}, {t_id}, 'Much better', {random.randint(70, 100)}, 'approved', '{review_date_2}');")

sql_statements.extend(submissions_sql)
sql_statements.extend(reviews_sql)

with open(output_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(sql_statements))

print(f"Generated {len(sql_statements)} SQL statements in {output_file}")
