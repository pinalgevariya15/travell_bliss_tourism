from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["full_name", "email", "mobile_number", "subject", "description"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Full Name", "required": "true"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Email", "required": "true"}),
            "mobile_number": forms.TextInput(attrs={"class": "form-control", "placeholder": "Mobile Number", "required": "true", "maxlength": "10"}),
            "subject": forms.TextInput(attrs={"class": "form-control", "placeholder": "Subject", "required": "true"}),
            "description": forms.Textarea(attrs={"class": "form-control", "placeholder": "Description", "rows": 5, "required": "true"}),
        }
