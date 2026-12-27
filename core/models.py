from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()
    course = models.CharField(max_length=100)

    department = models.ForeignKey(
    Department,
    on_delete=models.CASCADE,
    null=True,
    blank=True
    )

    def __str__(self):
        return self.name

class StudentProfile(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE
    )
    phone = models.CharField(max_length=15)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.student.name + " Profile"

class Course(models.Model):
    name = models.CharField(max_length=100)

    students = models.ManyToManyField(
        Student,
        blank=True,
        related_name='enrolled_courses'
    )

    def __str__(self):
        return self.name
