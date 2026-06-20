from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import AcademicDocument

class DocumentRepositoryView(LoginRequiredMixin, ListView):
    model = AcademicDocument
    template_name = 'repository/vault.html'
    context_object_name = 'documents'

    def get_queryset(self):
        queryset = AcademicDocument.objects.all().order_by('-uploaded_at')
        
        # Intercept and process searching and filtering inputs cleanly
        search_query = self.request.GET.get('search')
        sem_filter = self.request.GET.get('semester')
        
        if search_query:
            queryset = queryset.filter(title__icontains=search_query) | queryset.filter(subject_tag__icontains=search_query)
        if sem_filter:
            queryset = queryset.filter(semester=sem_filter)
            
        return queryset

class DocumentUploadView(LoginRequiredMixin, CreateView):
    model = AcademicDocument
    fields = ['title', 'subject_tag', 'semester', 'file_attachment']
    template_name = 'repository/upload_form.html'
    success_url = reverse_lazy('repository:vault')

    def form_valid(self, form):
        form.instance.uploader = self.request.user
        return super().form_valid(form)