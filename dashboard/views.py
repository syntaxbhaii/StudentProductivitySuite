from django.shortcuts import render
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum
from attendance.models import SubjectAttendance
from grades.models import AcademicCourse
from expenses.models import Expense
import datetime
import json

class CentralDashboardHomeView(LoginRequiredMixin, View):
    def get(self, request):
        user = request.user
        
        # 1. Fetch data for our attendance metrics summaries
        attendance_list = SubjectAttendance.objects.filter(student=user)
        avg_attendance = sum(s.percentage for s in attendance_list) / len(attendance_list) if attendance_list.exists() else 0.0
        
        # Assemble dataset structures specifically for Chart.js implementation
        attendance_labels = [s.subject_name for s in attendance_list]
        attendance_values = [float(s.percentage) for s in attendance_list]

        # 2. Fetch data for our academic metrics summaries
        grade_records = AcademicCourse.objects.filter(student=user)
        total_credits = grade_records.aggregate(Sum('credits'))['credits__sum'] or 0
        weighted_points = sum(c.credits * c.grade_point for c in grade_records)
        current_cgpa = round(weighted_points / total_credits, 2) if total_credits > 0 else 0.00

        # 3. Fetch data for our financial metrics summaries
        curr_month = datetime.date.today().month
        monthly_financial_outlay = Expense.objects.filter(student=user, date_incurred__month=curr_month).aggregate(Sum('amount'))['amount__sum'] or 0.00
        
        expense_records = Expense.objects.filter(student=user)
        expense_labels = []
        expense_values = []
        for cat_key, cat_label in Expense.CATEGORY_CHOICES:
            cat_total = expense_records.filter(category=cat_key).aggregate(Sum('amount'))['amount__sum'] or 0
            if cat_total > 0:
                expense_labels.append(cat_label)
                expense_values.append(float(cat_total))

        context = {
            'avg_attendance': round(avg_attendance, 2),
            'current_cgpa': current_cgpa,
            'monthly_financial_outlay': monthly_financial_outlay,
            
            # Serialize arrays into clean JSON strings for our charts
            'attendance_labels_json': json.dumps(attendance_labels),
            'attendance_values_json': json.dumps(attendance_values),
            'expense_labels_json': json.dumps(expense_labels),
            'expense_values_json': json.dumps(expense_values),
        }
        return render(request, 'dashboard/home.html', context)