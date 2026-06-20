from django.urls import path
from .views import GradeDashboardView, CourseCreateView, CourseDeleteView

app_name = 'grades'

urlpatterns = [
    path('', GradeDashboardView.as_view(), name='dashboard'),
    path('add/', CourseCreateView.as_view(), name='add'),
    path('delete/<int:pk>/', CourseDeleteView.as_view(), name='delete'),
]