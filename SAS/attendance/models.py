from django.db import models

# Create your models here.
# Create a single Django model to represent a student. This model should include the following fields:
# name: A CharField to store the student's name.
# student_id: A CharField to store a unique student ID.
# is_present: A BooleanField to track attendance for a given day.
# date: A DateField to record the date of attendance.

class Student(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=25, unique=True)
    is_present = models.BooleanField(default=False)
    date = models.DateField()
    
