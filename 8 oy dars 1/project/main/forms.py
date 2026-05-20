from django import forms
from django.core.validators import ValidationError

from .models import Student , Course

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        widgets = {                                                                                                         
                'full_name' : forms.TextInput(attrs={
                    "class" : "form-control"
                }) , 
            
                'age' : forms.NumberInput(attrs={
                    'class' : "form-control"
                }) ,
                
                'course' : forms.Select(attrs={
                    'class' : 'form-select'
                }) , 
                'study_center' : forms.Select(attrs={
                    'class' : 'form-select'
                }) , 
                'image' : forms.FileInput(attrs={
                    'class' : 'form-control'
                })
            }
        
        def clean(self):
            cleaned_data = super().clean()

            age = cleaned_data.get('age')
            if age <= 7:
                raise ValidationError("O'quvchi kamida maktab yoshida bo'lishi kerak")

            full_name = cleaned_data.get('full_name')
            if not full_name.istitle() : 
                raise ValidationError('Ism katta harf bilan boshlanishi kerak')

            return cleaned_data


# ----------------------------------------------------------


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'
        widgets = {                                                                                                         
                'name' : forms.TextInput(attrs={
                    "class" : "form-control"
                }) , 

                'current_level' : forms.Select(attrs={
                    'class' : 'form-select'
                }) , 
                'study_center' : forms.Select(attrs={
                    'class' : 'form-select'
                })
            }
        
        def clean(self):
            cleaned_data = super().clean()

            name = cleaned_data.get('name')
            if not name.istitle() : 
                raise ValidationError('Kurs nomi katta harf bilan boshlanishi kerak')

            study_center = cleaned_data.get('study_center')
            if not study_center.istitle():
                raise ValidationError("O'quv markaz nomi katta harf bilan boshlanishi kerak")

            return cleaned_data