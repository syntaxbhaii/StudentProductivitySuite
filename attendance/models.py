from django.db import models
from django.contrib.auth.models import User

class SubjectAttendance(models.Model):
    """
    Model representing attendance metrics for a single course or subject.
    """
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='attendance_records')
    # CORRECTED: Removed max_digits parameter from CharField
    subject_name = models.CharField(max_length=100)
    total_classes = models.PositiveIntegerField(default=0)
    attended_classes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.subject_name} ({self.student.username})"

    @property
    def percentage(self):
        if self.total_classes == 0:
            return 0.0
        return round((self.attended_classes / self.total_classes) * 100, 2)

    @property
    def analysis(self):
        pct = self.percentage
        target = 75.0
        result = {
            'percentage': pct,
            'status': 'Safe' if pct >= target else 'Shortage',
            'classes_needed': 0,
            'can_miss': 0
        }
        
        if pct < target:
            # Formula: (Attended + X) / (Total + X) = 0.75 => X = (0.75*Total - Attended) / 0.25
            needed = int((0.75 * self.total_classes - self.attended_classes) / 0.25)
            result['classes_needed'] = max(0, needed)
        else:
            # Formula: Attended / (Total + Y) = 0.75 => Y = (Attended / 0.75) - Total
            if target > 0:
                allowed_total = int(self.attended_classes / 0.75)
                result['can_miss'] = max(0, allowed_total - self.total_classes)
        return result