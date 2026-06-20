from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Sum
from .models import AcademicCourse

class GradeDashboardView(LoginRequiredMixin, ListView):
    """
    Class-Based View to process, aggregate, and display a student's
    cumulative CGPA and semester-wise SGPA tracking index.
    """
    model = AcademicCourse
    template_name = 'grades/dashboard.html'
    context_object_name = 'courses'

    def get_queryset(self):
        return AcademicCourse.objects.filter(student=self.request.user).order_by('semester')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        courses = self.get_queryset()
        
        # Core mathematical logic: CGPA = Σ(Credit × Grade Point) / Σ(Credits)
        total_credits = courses.aggregate(Sum('credits'))['credits__sum'] or 0
        weighted_points = sum(c.credits * c.grade_point for c in courses)
        
        cgpa = round(weighted_points / total_credits, 2) if total_credits > 0 else 0.00
        percentage = round((cgpa - 0.75) * 10, 2) if cgpa > 0 else 0.00
        
        # Calculate individual Semester Grade Point Average (SGPA)
        sem_breakdown = {}
        distinct_semesters = set(courses.values_list('semester', flat=True))
        for sem in sorted(distinct_semesters):
            sem_courses = courses.filter(semester=sem)
            sem_cred = sem_courses.aggregate(Sum('credits'))['credits__sum'] or 0
            sem_weighted = sum(c.credits * c.grade_point for c in sem_courses)
            sem_breakdown[sem] = round(sem_weighted / sem_cred, 2) if sem_cred > 0 else 0.00

        context.update({
            'total_credits': total_credits,
            'cgpa': cgpa,
            'percentage': percentage,
            'sem_breakdown': sem_breakdown
        })
        return context

class CourseCreateView(LoginRequiredMixin, CreateView):
    model = AcademicCourse
    fields = ['course_code', 'credits', 'earned_grade', 'semester']
    template_name = 'grades/course_form.html'
    success_url = reverse_lazy('grades:dashboard')

    def form_valid(self, form):
        form.instance.student = self.request.user
        return super().form_valid(form)

class CourseDeleteView(LoginRequiredMixin, DeleteView):
    model = AcademicCourse
    template_name = 'grades/confirm_delete.html'
    success_url = reverse_lazy('grades:dashboard')
    
    def get_queryset(self):
        return AcademicCourse.objects.filter(student=self.request.user)