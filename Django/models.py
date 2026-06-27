from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=100)
    teacher = models.CharField(max_length=100)
    hours = models.IntegerField()

    def __str__(self):
        return self.title