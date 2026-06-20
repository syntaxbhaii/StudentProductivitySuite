from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Sum
from .models import Expense
import datetime

class ExpenseListView(LoginRequiredMixin, ListView):
    model = Expense
    template_name = 'expenses/ledger.html'
    context_object_name = 'expenses'

    def get_queryset(self):
        return Expense.objects.filter(student=self.request.user).order_by('-date_incurred')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        records = self.get_queryset()
        
        # Calculate overall expense summary statistics
        total_spent = records.aggregate(Sum('amount'))['amount__sum'] or 0.00
        
        # Monthly filtering calculation
        curr_month = datetime.date.today().month
        monthly_spent = records.filter(date_incurred__month=curr_month).aggregate(Sum('amount'))['amount__sum'] or 0.00
        
        # Category breakdown grouping logic execution
        category_data = {}
        for cat_key, cat_label in Expense.CATEGORY_CHOICES:
            cat_sum = records.filter(category=cat_key).aggregate(Sum('amount'))['amount__sum'] or 0.00
            if cat_sum > 0:
                category_data[cat_label] = float(cat_sum)

        context.update({
            'total_spent': total_spent,
            'monthly_spent': monthly_spent,
            'category_data': category_data
        })
        return context

class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    fields = ['title', 'amount', 'category', 'date_incurred']
    template_name = 'expenses/expense_form.html'
    success_url = reverse_lazy('expenses:ledger')

    def form_valid(self, form):
        form.instance.student = self.request.user
        return super().form_valid(form)

class ExpenseUpdateView(LoginRequiredMixin, UpdateView):
    model = Expense
    fields = ['title', 'amount', 'category', 'date_incurred']
    template_name = 'expenses/expense_form.html'
    success_url = reverse_lazy('expenses:ledger')

    def get_queryset(self):
        return Expense.objects.filter(student=self.request.user)

class ExpenseDeleteView(LoginRequiredMixin, DeleteView):
    model = Expense
    template_name = 'expenses/confirm_delete.html'
    success_url = reverse_lazy('expenses:ledger')

    def get_queryset(self):
        return Expense.objects.filter(student=self.request.user)