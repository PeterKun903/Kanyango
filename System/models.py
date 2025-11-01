from django.db import models
from django.urls import reverse # For get_absolute_url
from django.contrib.auth.models import User # For Teacher linking (optional, but good practice)

class BaseModel(models.Model):
    """
    An abstract base class that provides self-updating
    `created_at` and `updated_at` fields.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True # This makes it an abstract base class, not a table in the DB

class Student(BaseModel):
    """
    Represents a student in the school.
    """
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    student_id = models.CharField(max_length=20, unique=True, help_text="Unique identifier for the student.")
    email = models.EmailField(unique=True, help_text="Student's email address.")
    phone_number = models.CharField(max_length=20, blank=True, null=True, help_text="Student's phone number.")
    grade = models.CharField(max_length=10, default='N/A', help_text="Current grade level of the student (e.g., '10', 'Grade 10').")

    class Meta:
        ordering = ['last_name', 'first_name'] # Default ordering for students

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"

    def get_absolute_url(self):
        """Returns the URL to access a particular instance of Student."""
        return reverse('student_detail', kwargs={'pk': self.pk})

class Teacher(BaseModel):
    """
    Represents a teacher in the school, optionally linked to a Django User.
    """
    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True,
                                help_text="Optional link to a Django user account for login.")
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    employee_id = models.CharField(max_length=20, unique=True, help_text="Unique employee ID for the teacher.")
    email = models.EmailField(unique=True, help_text="Teacher's professional email address.")
    phone_number = models.CharField(max_length=20, blank=True, null=True, help_text="Teacher's phone number.")
    subject_specialty = models.CharField(max_length=100, blank=True, null=True,
                                        help_text="Main subject(s) the teacher specializes in.")

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"Prof. {self.first_name} {self.last_name}"

    def get_absolute_url(self):
        """Returns the URL to access a particular instance of Teacher."""
        return reverse('teacher_detail', kwargs={'pk': self.pk})

class Course(BaseModel):
    """
    Represents a course offered by the school.
    """
    title = models.CharField(max_length=200, help_text="Full title of the course.")
    course_code = models.CharField(max_length=10, unique=True, help_text="Short, unique code for the course (e.g., 'CS101').")
    description = models.TextField(blank=True, null=True, help_text="Detailed description of the course content.")
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True,
                                related_name='courses_taught', help_text="The teacher assigned to this course.")
    credits = models.IntegerField(default=3, help_text="Number of credits the course is worth.")

    class Meta:
        ordering = ['title']

    def __str__(self):
        return f"{self.title} ({self.course_code})"

    def get_absolute_url(self):
        """Returns the URL to access a particular instance of Course."""
        return reverse('course_detail', kwargs={'pk': self.pk})

class Enrollment(BaseModel):
    """
    Represents a student's enrollment in a specific course.
    """
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments',
                                help_text="The student who is enrolling.")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments',
                               help_text="The course the student is enrolling in.")
    enrollment_date = models.DateField(auto_now_add=True, help_text="The date when the student enrolled.")
    grade_achieved = models.CharField(max_length=5, blank=True, null=True,
                                      help_text="The final grade achieved in the course (e.g., 'A', 'B+', 'Pass', 'Fail').")

    class Meta:
        unique_together = ('student', 'course') # A student can enroll in a course only once
        ordering = ['enrollment_date']

    def __str__(self):
        return f"{self.student.first_name} {self.student.last_name} enrolled in {self.course.title}"
