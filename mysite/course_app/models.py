from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator



ROLE_CHOICES = (
    ("admin", "Admin"),
    ("teacher", "Teacher"),
    ("student", "Student"),
)


class User(AbstractUser):
    full_name = models.CharField(max_length=128, null=True, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="student")

    def __str__(self):
        return self.username



class Category(models.Model):
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name



class Course(models.Model):
    LEVEL_CHOICES = (
        ("beginner", "Начальный"),
        ("intermediate", "Средний"),
        ("advanced", "Продвинутый"),
    )

    owner = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={"role": "teacher"})
    course_name = models.CharField(max_length=128)
    description = models.TextField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="beginner")
    price = models.PositiveIntegerField(default=0)
    video = models.URLField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name



class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=128)
    video_url = models.URLField(null=True, blank=True)
    content = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.title



class Assignment(models.Model):
    LEVEL_CHOICES = (
        ("easy", "Легкий"),
        ("medium", "Средний"),
        ("hard", "Сложный"),
    )
    TYPE_CHOICES = (
        ("text", "Текст"),
        ("test", "Тест"),
        ("file", "Файл"),
    )

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="assignments")
    title = models.CharField(max_length=128)
    description = models.TextField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="easy")
    due_date = models.DateTimeField(null=True, blank=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="text")
    submitted_by = models.ManyToManyField(User, blank=True, related_name="submitted_assignments")

    def __str__(self):
        return self.title



class Exam(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="exams")
    title = models.CharField(max_length=128)
    questions = models.TextField()  # json хранение вопросов
    passing_score = models.PositiveIntegerField(default=50)

    def __str__(self):
        return self.title


class Certificate(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={"role": "student"})
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    issued_at = models.DateField(auto_now_add=True)
    certificate_url = models.URLField()

    def __str__(self):
        return f"{self.student} - {self.course}"


class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="reviews")
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.user} - {self.course}"


class Strike(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="strikes",
                                limit_choices_to={"role": "student"})
    date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('student', 'date')
        ordering = ['-date']

    def __str__(self):
        return f"{self.student} - {self.date} ({'Active' if self.is_active else 'Inactive'})"

