from django.shortcuts import render, redirect
from django.http import HttpResponse
from openpyxl import Workbook
from .models import FormSubmission
from .forms import SubmissionForm
import qrcode
from django.urls import reverse
from django.contrib.admin.views.decorators import staff_member_required


# User Form
def form_submission(request):
    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            submission = form.save()  # Save first to get the instance
            return render(request, 'success.html', {
                'form_data': {
                    'name': submission.name,
                    'id_number': submission.id_number,
                    'degree': submission.degree,
                    'email': submission.email
                }
            })
    else:
        form = SubmissionForm()
    return render(request, 'form.html', {'form': form})


# QR Code Generator
def generate_qr(request):
    form_url = request.build_absolute_uri(reverse('form_submission'))
    qr = qrcode.make(form_url)
    response = HttpResponse(content_type="image/png")
    qr.save(response, "PNG")
    return response


# Admin Dashboard
@staff_member_required
def admin_dashboard(request):
    submissions = FormSubmission.objects.all()

    # Filtering
    if request.GET.get('gender'):
        submissions = submissions.filter(gender=request.GET['gender'])
    if request.GET.get('degree'):
        submissions = submissions.filter(degree__icontains=request.GET['degree'])
    if request.GET.get('age_min'):
        submissions = submissions.filter(age__gte=request.GET['age_min'])
    if request.GET.get('age_max'):
        submissions = submissions.filter(age__lte=request.GET['age_max'])

    # Excel Export
    if 'export' in request.GET:
        wb = Workbook()
        ws = wb.active
        ws.append(['Name', 'Age', 'Gender', 'ID', 'Email', 'Degree', 'Phone', 'Date'])
        for sub in submissions:
            ws.append([sub.name, sub.age, sub.get_gender_display(), sub.id_number,
                       sub.email, sub.degree, sub.phone_number, sub.submission_date])

        response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
        response['Content-Disposition'] = 'attachment; filename=submissions.xlsx'
        wb.save(response)
        return response

    return render(request, 'admin_view.html', {
        'submissions': submissions,
        'genders': dict(GENDER_CHOICES).values()
    })