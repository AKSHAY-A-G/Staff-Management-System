from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'age', 'department', 'join_date']
        widgets = {
            'join_date': forms.DateInput(attrs={'type': 'date'})  # adds calendar picker
        }