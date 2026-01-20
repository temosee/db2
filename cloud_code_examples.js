// Cloud Code definitions for Back4app (Parse Server)
// Эти функции реализуют бизнес-логику на стороне сервера, аналогично хранимым процедурам в SQL.

// 1. Найти студентов с долгами (аналог SQL запроса 1)
Parse.Cloud.define("getStudentsWithDebt", async (request) => {
  const courseId = request.params.courseId; // e.g., "CourseObjectId"
  const debtThreshold = 2; // Более 2 несданных ДЗ

  // Получаем курс
  const courseQuery = new Parse.Query("Courses");
  const course = await courseQuery.get(courseId);

  // Все модули курса
  const moduleQuery = new Parse.Query("Modules");
  moduleQuery.equalTo("course", course);
  const modules = await moduleQuery.find();

  // Все уроки этих модулей
  const lessonQuery = new Parse.Query("Lessons");
  lessonQuery.containedIn("module", modules);
  const lessons = await lessonQuery.find();

  // Все ДЗ этих уроков
  const hwQuery = new Parse.Query("Homeworks");
  hwQuery.containedIn("lesson", lessons);
  const homeworks = await hwQuery.find();
  
  if (homeworks.length === 0) return [];

  // Находим всех студентов курса
  const enrollmentQuery = new Parse.Query("Enrollments");
  enrollmentQuery.equalTo("course", course);
  enrollmentQuery.include("student");
  const enrollments = await enrollmentQuery.find();
  
  const debtors = [];

  for (let enr of enrollments) {
    const student = enr.get("student");
    let failedCount = 0;

    // Для каждого студента проверяем каждое ДЗ
    // (В реальном Cloud Code это лучше оптимизировать через Aggregate Pipeline, но здесь логика JS)
    for (let hw of homeworks) {
      const subQuery = new Parse.Query("Submissions");
      subQuery.equalTo("homework", hw);
      subQuery.equalTo("student", student);
      
      const submission = await subQuery.first();
      
      let isPassed = false;
      if (submission) {
        const revQuery = new Parse.Query("Reviews");
        revQuery.equalTo("submission", submission);
        revQuery.equalTo("status", "approved");
        const review = await revQuery.first();
        if (review) isPassed = true;
      }
      
      if (!isPassed) failedCount++;
    }

    if (failedCount > debtThreshold) {
      debtors.push({
        id: student.id,
        name: student.get("name"),
        failed: failedCount
      });
    }
  }

  return debtors;
});

// 2. Рейтинг преподавателей по скорости проверки (аналог SQL запроса 4)
Parse.Cloud.define("getTeacherSpeedRating", async (request) => {
  const query = new Parse.Query("Reviews");
  query.include("teacher");
  query.include("submission");
  query.exists("teacher"); // Только где есть учитель
  query.limit(1000); 

  const reviews = await query.find();
  const stats = {}; // { teacherId: { totalTime: 0, count: 0, name: "" } }

  for (let review of reviews) {
    const teacher = review.get("teacher");
    const submission = review.get("submission");
    
    if (!teacher || !submission) continue;

    const reviewedAt = review.createdAt;
    const submittedAt = submission.createdAt;
    
    // Разница в часах
    const diffHours = (reviewedAt - submittedAt) / (1000 * 60 * 60);

    if (!stats[teacher.id]) {
      stats[teacher.id] = { 
        name: teacher.get("name"), 
        totalTime: 0, 
        count: 0 
      };
    }
    
    stats[teacher.id].totalTime += diffHours;
    stats[teacher.id].count++;
  }

  const result = Object.values(stats).map(t => ({
    name: t.name,
    avgCheckTime: (t.totalTime / t.count).toFixed(2),
    reviewsCount: t.count
  }));

  // Сортировка (кто быстрее, тот выше)
  result.sort((a, b) => a.avgCheckTime - b.avgCheckTime);

  return result;
});
