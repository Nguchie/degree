from django.urls import path
from . import views

urlpatterns = [
    # User-facing URLs
    path('form/', views.form_submission, name='form_submission'),
    path('qr/', views.generate_qr, name='generate_qr'),

    # Admin URLs
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # Success page
    path('success/', lambda r: render(r, 'success.html'), name='success_page'),
]