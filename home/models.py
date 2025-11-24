from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('student', 'Student'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')

   
    roll_number = models.CharField(max_length=20, unique=True, null=True, blank=True)
    department = models.CharField(max_length=100, null=True, blank=True)
    year_of_admission = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.username} ({self.role})"

class Course(models.Model):
    name =models.CharField(max_length=200)
    description =models.TextField()
    image = models.ImageField(upload_to="courses/", null=True, blank=True)
    pdf_file = models.FileField(upload_to="courses/pdfs/", null=True, blank=True)
    video_url = models.URLField(null=True, blank=True)
    created_at =models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
class Endrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'student'})
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_on = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('student', 'course')  

    def __str__(self):
        return f"{self.student.username} - {self.course.name}"