from django import forms
from .models import Employee, Candidate, Attendance


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['employee_id', 'name', 'department', 'skills', 'salary', 'experience']
        widgets = {
            'employee_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. EMP001'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter full name'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Engineering'}),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'e.g. Python, Django, SQL'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 50000'}),
            'experience': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 3'}),
        }

    def clean_employee_id(self):
        employee_id = self.cleaned_data.get('employee_id')
        if Employee.objects.filter(employee_id=employee_id).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("This Employee ID already exists.")
        return employee_id.upper()

    def clean_salary(self):
        salary = self.cleaned_data.get('salary')
        if salary is not None and salary < 0:
            raise forms.ValidationError("Salary cannot be negative.")
        return salary

    def clean_experience(self):
        experience = self.cleaned_data.get('experience')
        if experience is not None and experience < 0:
            raise forms.ValidationError("Experience cannot be negative.")
        return experience


class CandidateForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['candidate_id', 'name', 'email', 'phone', 'job_role', 'skills', 'experience', 'resume_text', 'resume_file']
        widgets = {
            'candidate_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. CAN001'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter full name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. +1234567890'}),
            'job_role': forms.Select(attrs={'class': 'form-select'}, choices=[
                ('', 'Select Job Role'),
                ('Python Developer', 'Python Developer'),
                ('Frontend Developer', 'Frontend Developer'),
                ('Data Analyst', 'Data Analyst'),
                ('Java Developer', 'Java Developer'),
                ('Full Stack Developer', 'Full Stack Developer'),
            ]),
            'skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'e.g. Python, Django, SQL'}),
            'experience': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 2'}),
            'resume_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Paste resume text here...'}),
            'resume_file': forms.FileInput(attrs={'class': 'form-control'}),
        }

    def clean_candidate_id(self):
        candidate_id = self.cleaned_data.get('candidate_id')
        if Candidate.objects.filter(candidate_id=candidate_id).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("This Candidate ID already exists.")
        return candidate_id.upper()

    def clean_experience(self):
        experience = self.cleaned_data.get('experience')
        if experience is not None and experience < 0:
            raise forms.ValidationError("Experience cannot be negative.")
        return experience


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['employee', 'date', 'status']
        widgets = {
            'employee': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        employee = cleaned_data.get('employee')
        date = cleaned_data.get('date')
        if employee and date:
            if Attendance.objects.filter(employee=employee, date=date).exclude(pk=self.instance.pk).exists():
                raise forms.ValidationError(f"Attendance for {employee.name} on {date} already exists.")
        return cleaned_data
