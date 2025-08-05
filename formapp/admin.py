from django.contrib import admin
from .models import FormSubmission


@admin.register(FormSubmission)
class FormSubmissionAdmin(admin.ModelAdmin):
    # What appears in the list view
    list_display = ('name', 'age', 'gender', 'id_number', 'email', 'degree', 'phone_number', 'submission_date')

    # Filter options on the right side
    list_filter = ('gender', 'degree', 'submission_date')

    # Searchable fields
    search_fields = ('name', 'id_number', 'email', 'phone_number')

    # Fields that can't be edited
    readonly_fields = ('submission_date',)

    # How fields are grouped in detail view
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'age', 'gender', 'id_number')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone_number')
        }),
        ('Education', {
            'fields': ('degree',)
        }),
        ('Metadata', {
            'fields': ('submission_date',),
            'classes': ('collapse',)  # Makes this section collapsible
        }),
    )

    # Adds a date hierarchy navigation at the top
    date_hierarchy = 'submission_date'

    # Shows more entries per page
    list_per_page = 25

    # Makes the list view editable for certain fields
    list_editable = ('degree', 'email')  # Fields that can be edited directly from list view