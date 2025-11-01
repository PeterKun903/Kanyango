from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Student, Teacher, Course, Enrollment
from .forms import StudentForm, TeacherForm, CourseForm, EnrollmentForm
from django.contrib.auth.mixins import LoginRequiredMixin # For securing views

# --- Home View ---
def home_view(request):
    return render(request, 'home.html')

# --- Student Views ---
class StudentListView(ListView):
    model = Student
    template_name = 'student_list.html'
    context_object_name = 'students'
    ordering = ['last_name', 'first_name']

class StudentDetailView(DetailView):
    model = Student
    template_name = 'student_detail.html'
    context_object_name = 'student'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['enrollments'] = self.object.enrollments.all()
        return context

class StudentCreateView(LoginRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'student_form.html'
    success_url = reverse_lazy('student_list') # Redirect to student list after creation

class StudentUpdateView(LoginRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'student_form.html'
    context_object_name = 'student'

    def get_success_url(self):
        return reverse_lazy('student_detail', kwargs={'pk': self.object.pk})

class StudentDeleteView(LoginRequiredMixin, DeleteView):
    model = Student
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('student_list')
    context_object_name = 'object' # generic name for object to be deleted

# --- Teacher Views ---
class TeacherListView(ListView):
    model = Teacher
    template_name = 'teacher_list.html'
    context_object_name = 'teachers'
    ordering = ['last_name', 'first_name']

class TeacherDetailView(DetailView):
    model = Teacher
    template_name = 'teacher_detail.html'
    context_object_name = 'teacher'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['courses'] = self.object.courses_taught.all()
        return context

class TeacherCreateView(LoginRequiredMixin, CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teacher_form.html'
    success_url = reverse_lazy('teacher_list')

class TeacherUpdateView(LoginRequiredMixin, UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teacher_form.html'
    context_object_name = 'teacher'

    def get_success_url(self):
        return reverse_lazy('teacher_detail', kwargs={'pk': self.object.pk})

class TeacherDeleteView(LoginRequiredMixin, DeleteView):
    model = Teacher
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('teacher_list')
    context_object_name = 'object'

# --- Course Views ---
class CourseListView(ListView):
    model = Course
    template_name = 'course_list.html'
    context_object_name = 'courses'
    ordering = ['title']

class CourseDetailView(DetailView):
    model = Course
    template_name = 'course_detail.html'
    context_object_name = 'course'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['enrollments'] = self.object.enrollments.all()
        return context

class CourseCreateView(LoginRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'course_form.html'
    success_url = reverse_lazy('course_list')

class CourseUpdateView(LoginRequiredMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'course_form.html'
    context_object_name = 'course'

    def get_success_url(self):
        return reverse_lazy('course_detail', kwargs={'pk': self.object.pk})

class CourseDeleteView(LoginRequiredMixin, DeleteView):
    model = Course
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('course_list')
    context_object_name = 'object'

# --- Enrollment Views ---
class EnrollmentListView(ListView):
    model = Enrollment
    template_name = 'enrollment_list.html'
    context_object_name = 'enrollments'
    ordering = ['enrollment_date']

class EnrollmentDetailView(DetailView):
    model = Enrollment
    template_name = 'enrollment_detail.html'
    context_object_name = 'enrollment'

class EnrollmentCreateView(LoginRequiredMixin, CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollment_form.html'
    success_url = reverse_lazy('enrollment_list')

class EnrollmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollment_form.html'
    context_object_name = 'enrollment'

    def get_success_url(self):
        return reverse_lazy('enrollment_detail', kwargs={'pk': self.object.pk})

class EnrollmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Enrollment
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('enrollment_list')
    context_object_name = 'object'