from django.db import models

GENDER_CHOICES = [('M', 'Male'), ('F', 'Female'), ('O', 'Other')]

class FormSubmission(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    id_number = models.CharField(max_length=50, unique=True)
    email = models.EmailField()
    degree = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    phone_number = models.CharField(max_length=15)
    submission_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.id_number})"