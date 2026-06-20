from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import SubjectAttendance
from .forms import AttendanceForm

class AttendanceListView(LoginRequiredMixin, ListView):
    model = SubjectAttendance
    template_name = 'attendance/list.html'
    context_object_name = 'subjects'

    def get_queryset(self):
        return SubjectAttendance.objects.filter(student=self.request.user)

class AttendanceCreateView(LoginRequiredMixin, CreateView):
    model = SubjectAttendance
    form_class = AttendanceForm
    template_name = 'attendance/form.html'
    success_url = reverse_lazy('attendance:list')

    def form_valid(self, form):
        form.instance.student = self.request.user
        return super().form_valid(form)

class AttendanceUpdateView(LoginRequiredMixin, UpdateView):
    model = SubjectAttendance
    form_class = AttendanceForm
    template_name = 'attendance/form.html'
    success_url = reverse_lazy('attendance:list')

    def get_queryset(self):
        return SubjectAttendance.objects.filter(student=self.request.user)

class AttendanceDeleteView(LoginRequiredMixin, DeleteView):
    model = SubjectAttendance
    template_name = 'attendance/confirm_delete.html'
    success_url = reverse_lazy('attendance:list')

    def get_queryset(self):
        return SubjectAttendance.objects.filter(student=self.request.user)