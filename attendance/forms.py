from django import forms
from .models import SubjectAttendance

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = SubjectAttendance
        fields = ['subject_name', 'total_classes', 'attended_classes']
        
    def clean(self):
        cleaned_data = super().clean()
        total = cleaned_data.get('total_classes', 0)
        attended = cleaned_data.get('attended_classes', 0)
        
        if attended > total:
            raise forms.ValidationError("Attended classes cannot exceed the total number of classes scheduled.")
        return cleaned_data