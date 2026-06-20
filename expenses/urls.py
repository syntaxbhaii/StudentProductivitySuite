from django.urls import path
from .views import ExpenseListView, ExpenseCreateView, ExpenseUpdateView, ExpenseDeleteView

app_name = 'expenses'

urlpatterns = [
    path('', ExpenseListView.as_view(), name='ledger'),
    path('add/', ExpenseCreateView.as_view(), name='add'),
    path('edit/<int:pk>/', ExpenseUpdateView.as_view(), name='edit'),
    path('delete/<int:pk>/', ExpenseDeleteView.as_view(), name='delete'),
]