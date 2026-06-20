from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
import os

def validate_file_extension(value):
    ext = os.path.splitext(value.name)[1]
    valid_extensions = ['.pdf', '.docx', '.jpg', '.jpeg', '.png']
    if not ext.lower() in valid_extensions:
        raise ValidationError(f'Unsupported format. Allowed extensions: {", ".join(valid_extensions)}')

class AcademicDocument(models.Model):
    """
    Model representing user-uploaded resource documents (Notes, PYQs).
    Includes server-side extension validation filters.
    """
    uploader = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='uploaded_docs')
    # CORRECTED: Removed max_digits parameters from CharFields below
    title = models.CharField(max_length=150)
    subject_tag = models.CharField(max_length=100)
    semester = models.PositiveIntegerField(default=1)
    file_attachment = models.FileField(upload_to='academic_vault/', validators=[validate_file_extension])
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.subject_tag}"