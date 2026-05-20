from django.db import models

class Study_Center(models.Model):

    name = models.CharField(max_length=255)
    adress = models.CharField(max_length=255 , null=True , blank=True)

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f'Pk {self.pk} , Nomi : {self.name}'
    

class Course(models.Model):


    LEVEL = [
        ('A1' , 'A1'),
        ('A2' , 'A2'),
        ('B1' , 'B1'),
        ('B2' , 'B2'),
        ('C1' , 'C1')
    ]

    name =  models.CharField(max_length=255)
    current_level = models.CharField(choices=LEVEL , default='A1')
    study_center = models.ForeignKey(Study_Center , on_delete=models.CASCADE)

    def __str__(self):
            return self.name
    
    def __repr__(self):
        return f'Pk {self.pk} , Nomi : {self.name}'

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    age = models.SmallIntegerField(default=0)
    course = models.ForeignKey(Course , on_delete=models.CASCADE)
    study_center = models.ForeignKey(Study_Center , on_delete=models.SET_NULL , null=True)
    image = models.ImageField(upload_to='images/', null=True , blank=True)

