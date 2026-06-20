from django.urls import path
from .views import DocumentRepositoryView, DocumentUploadView

app_name = 'repository'

urlpatterns = [
    path('', DocumentRepositoryView.as_view(), name='vault'),
    path('upload/', DocumentUploadView.as_view(), name='upload'),
]