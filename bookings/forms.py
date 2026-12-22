from django import forms

from .models import JobCard


class JobCardForm(forms.ModelForm):
    class Meta:
        model = JobCard
        fields = [
            'customer_name',
            'phone',
            'email',
            'service_address',
            'ac_type',
            'number_of_ac_units',
            'brand',
            'issue_description',
        ]
        labels = {
            'customer_name': 'Name',
            'phone': 'Phone Number',
            'email': 'Email Address',
            'service_address': 'Current Address',
            'ac_type': 'AC Type',
            'number_of_ac_units': 'How Many AC Units?',
            'brand': 'AC Brand',
            'issue_description': 'Issue Description',
        }
        widgets = {
            'number_of_ac_units': forms.NumberInput(attrs={'min': 1}),
            'service_address': forms.Textarea(attrs={'rows': 3}),
            'issue_description': forms.Textarea(attrs={'rows': 4}),
        }
