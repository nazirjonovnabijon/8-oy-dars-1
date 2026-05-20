from django.contrib import admin
from .models import Course , Study_Center , Student

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name' , 'current_level' , 'study_center']
    search_fields = ['name']

@admin.register(Study_Center)
class Study_CenterAdmin(admin.ModelAdmin):
    list_display = ['name' , 'adress']
    search_fields = ['name']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['full_name' , 'age' , 'course' , 'study_center']
    search_fields = ['full_name']
