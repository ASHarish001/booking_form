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
            'brand',
            'issue_description',
            'preferred_date',
        ]
        widgets = {
            'preferred_date': forms.DateInput(attrs={'type': 'date'}),
            'service_address': forms.Textarea(attrs={'rows': 3}),
            'issue_description': forms.Textarea(attrs={'rows': 4}),
        }
