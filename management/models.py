from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [('ADMIN', 'Admin'), ('TEACHER', 'Teacher'), ('STUDENT', 'Student'), ('PARENT', 'Parent')]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='STUDENT')
    phone_number = models.CharField(max_length=15, blank=True)

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    parent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='children', limit_choices_to={'role': 'PARENT'})
    grade_level = models.IntegerField()

class Course(models.Model):
    name = models.CharField(max_length=100)
    credits = models.DecimalField(max_digits=3, decimal_places=1)

class Classroom(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'TEACHER'})
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    room_number = models.CharField(max_length=10)
    days_of_week = models.CharField(max_length=20)

class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'STUDENT'})
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    class Meta:
        unique_together = ('student', 'classroom')

class Attendance(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=1, choices=[('P', 'Present'), ('A', 'Absent'), ('L', 'Late')])

class Grade(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='grades')
    assignment_name = models.CharField(max_length=100)
    score = models.DecimalField(max_digits=5, decimal_places=2)
    weight = models.DecimalField(max_digits=3, decimal_places=2, default=1.0)