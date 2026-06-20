from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Expense(models.Model):
    """
    Model representing individual financial log transactions for a student.
    Tracks monetary values with fixed-point accuracy.
    """
    CATEGORY_CHOICES = [
        ('Food', 'Food & Dining'),
        ('Travel', 'Travel & Transit'),
        ('Books', 'Books & Academics'),
        ('Entertainment', 'Entertainment'),
        ('Others', 'Others & Sundry'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='expenses')
    # CORRECTED: Removed invalid max_digits parameter from CharField
    title = models.CharField(max_length=150)
    # DecimalField correctly retains max_digits and decimal_places parameters
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='Food')
    date_incurred = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.title} - ₹{self.amount}"