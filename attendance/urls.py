from django.urls import path
from .views import AttendanceListView, AttendanceCreateView, AttendanceUpdateView, AttendanceDeleteView

app_name = 'attendance'

urlpatterns = [
    path('', AttendanceListView.as_view(), name='list'),
    path('add/', AttendanceCreateView.as_view(), name='add'),
    path('edit/<int:pk>/', AttendanceUpdateView.as_view(), name='edit'),
    path('delete/<int:pk>/', AttendanceDeleteView.as_view(), name='delete'),
]