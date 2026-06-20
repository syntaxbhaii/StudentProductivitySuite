from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class AcademicCourse(models.Model):
    """
    Model representing an individual course grade entry for a student.
    Enforces normalization bounds on credits and semester tracks.
    """
    GRADE_CHOICES = [
        ('O', 'Outstanding (10)'),
        ('A+', 'Excellent (9)'),
        ('A', 'Very Good (8)'),
        ('B+', 'Good (7)'),
        ('B', 'Above Average (6)'),
        ('C', 'Average (5)'),
        ('P', 'Pass (4)'),
        ('F', 'Fail (0)'),
    ]

    GRADE_POINTS = {'O': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6, 'C': 5, 'P': 4, 'F': 0}

    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='academic_courses')
    course_code = models.CharField(max_length=50)
    credits = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    earned_grade = models.CharField(max_length=2, choices=GRADE_CHOICES, default='O')
    semester = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(8)])

    def __str__(self):
        return f"{self.course_code} - Sem {self.semester}"

    @property
    def grade_point(self):
        return self.GRADE_POINTS.get(self.earned_grade, 0)