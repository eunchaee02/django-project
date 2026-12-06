from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, null=True, blank=True)
    last_name = models.CharField(max_length=50)

    age = models.IntegerField()
    course = models.CharField(max_length=100)

    email = models.EmailField(
        default="example@email.com",
        unique=True
    )

    year_level = models.IntegerField(default=1)

    student_id = models.CharField(
        default="23-SN-0000",
        max_length=20,
        unique=True
    )

    def __str__(self):
        return f"{self.student_id} - {self.first_name} {self.last_name}"


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20)

    first_name = models.CharField(max_length=50)
    middle_name = models.CharField(max_length=50, null=True, blank=True)
    last_name = models.CharField(max_length=50)

    age = models.IntegerField()
    email = models.EmailField(unique=True)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.teacher_id} - {self.first_name} {self.last_name}"