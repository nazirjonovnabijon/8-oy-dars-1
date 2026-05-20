from django.urls import path

from .views import *

urlpatterns = [
    path('' , all_students , name='all_students'),
    path('course/<int:course_id>/' , students_by_course , name='students_by_course'), 
    path('student/detail/<int:pk>/' , student_detail , name='student_detail'),
    path('student/add_student/' , add_student , name='add_student'),
    path('course/add_course/' , add_course ,name='add_course'),
    path('student/update_student/<int:pk>' , update_student , name="update_student")
]