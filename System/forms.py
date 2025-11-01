# core/forms.py

from django import forms
from .models import Student, Teacher, Course, Enrollment

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'date_of_birth', 'student_id', 'email', 'phone_number', 'grade']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['first_name', 'last_name', 'employee_id', 'email', 'phone_number', 'subject_specialty']

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'course_code', 'description', 'teacher', 'credits']

class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'course', 'grade_achieved']