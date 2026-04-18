from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    def __str__(self):
        return self.username


class StudentAccount(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="student_account",)
    firstname = models.CharField(max_length=100, blank=True)
    lastname = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    address = models.CharField(max_length=255, blank=True)
    avatar = models.FileField(upload_to="avatars/", null=True, blank=True)

    def __str__(self):
        return f"{self.firstname} {self.lastname}"


class MentorAccount(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name="mentor_account", )
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    birth_date = models.DateField(null=True, blank=True)
    address = models.CharField(max_length=255, blank=True)
    role = models.CharField(max_length=20, default="mentor")

    def __str__(self):
        return f"{self.firstname} {self.lastname}"


class Course(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, default="active")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class EnrollStudentToCourse(models.Model):
    student = models.ForeignKey(StudentAccount, on_delete=models.CASCADE, related_name="enrollments", )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="student_enrollments", )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} -> {self.course}"


class EnrollMentorToCourse(models.Model):
    mentor = models.ForeignKey(MentorAccount, on_delete=models.CASCADE, related_name="enrollments", )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="mentor_enrollments", )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.mentor} -> {self.course}"


class Grade(models.Model):
    student = models.ForeignKey(StudentAccount, on_delete=models.CASCADE, related_name="grades", )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="grades", )
    grade = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.course}: {self.grade}"


class ExamGrade(models.Model):
    student = models.ForeignKey(StudentAccount, on_delete=models.CASCADE, related_name="exam_grades", )
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="exam_grades")
    grade = models.IntegerField()
    bonus = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.course}: exam {self.grade}"


class Activity(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="activities",)
    student = models.ForeignKey(StudentAccount, on_delete=models.CASCADE, related_name="activities",)
    is_absent = models.BooleanField(default=False)
    late = models.BooleanField(default=False)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.course}"


class TimeTable(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="timetables", )
    start_time = models.TimeField()
    end_time = models.TimeField()
    week_day = models.CharField(max_length=20)
    is_exam = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.course} - {self.week_day}"
