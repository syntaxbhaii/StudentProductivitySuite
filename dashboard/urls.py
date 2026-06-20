from django.urls import path
from .views import CentralDashboardHomeView

app_name = 'dashboard'

urlpatterns = [
    path('', CentralDashboardHomeView.as_view(), name='home'),
]