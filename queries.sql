-- 1. Students with more than 2 failed homeworks on course ID=1
SELECT 
    u.id AS student_id,
    u.name AS student_name,
    COUNT(h.id) AS failed_homeworks_count
FROM users u
JOIN enrollments e ON u.id = e.student_id
JOIN courses c ON e.course_id = c.id
JOIN modules m ON c.id = m.course_id
JOIN lessons l ON m.id = l.module_id
JOIN homeworks h ON l.id = h.lesson_id
LEFT JOIN (
    SELECT DISTINCT s.homework_id, s.student_id
    FROM submissions s
    JOIN reviews r ON s.id = r.submission_id
    WHERE r.status = 'approved'
) passed_hw ON h.id = passed_hw.homework_id AND u.id = passed_hw.student_id
WHERE 
    c.id = 1
    AND passed_hw.homework_id IS NULL
GROUP BY u.id, u.name
HAVING COUNT(h.id) > 2;

-- 2. Course structure and average grades (Course ID=1)
SELECT 
    m.title AS module_title,
    l.title AS lesson_title,
    l.lesson_type,
    COALESCE(ROUND(AVG(r.grade), 2), 0) AS avg_score
FROM modules m
JOIN lessons l ON m.id = l.module_id
LEFT JOIN homeworks h ON l.id = h.lesson_id
LEFT JOIN submissions s ON h.id = s.homework_id
LEFT JOIN reviews r ON s.id = r.submission_id
WHERE m.course_id = 1
GROUP BY m.id, m.title, m.sort_order, l.id, l.title, l.lesson_type, l.sort_order
ORDER BY m.sort_order, l.sort_order;

-- 3. Submission history for specific student and homework
SELECT 
    s.attempt_number,
    s.submitted_at,
    r.comment AS teacher_comment,
    r.grade,
    r.status AS verdict,
    u.name AS teacher_name,
    r.reviewed_at
FROM submissions s
LEFT JOIN reviews r ON s.id = r.submission_id
LEFT JOIN users u ON r.teacher_id = u.id
WHERE 
    s.student_id = 11 
    AND s.homework_id = 3
ORDER BY s.attempt_number;

-- 4. Teachers rating by review speed
SELECT 
    u.name AS teacher_name,
    COUNT(r.id) AS reviews_count,
    ROUND(AVG((julianday(r.reviewed_at) - julianday(s.submitted_at)) * 24), 2) AS avg_check_time_hours
FROM reviews r
JOIN users u ON r.teacher_id = u.id
JOIN submissions s ON r.submission_id = s.id
GROUP BY u.id, u.name
ORDER BY avg_check_time_hours ASC;