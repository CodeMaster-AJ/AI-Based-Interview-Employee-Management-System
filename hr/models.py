from django.db import models


class Employee(models.Model):
    employee_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    skills = models.TextField(help_text="Comma-separated skills")
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    experience = models.IntegerField(help_text="Years of experience")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.employee_id})"

    class Meta:
        ordering = ['-created_at']


class Candidate(models.Model):
    STATUS_CHOICES = [
        ('Shortlisted', 'Shortlisted'),
        ('Pending', 'Pending'),
        ('Rejected', 'Rejected'),
        ('Selected', 'Selected'),
    ]

    candidate_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    job_role = models.CharField(max_length=100)
    skills = models.TextField(help_text="Comma-separated skills")
    experience = models.IntegerField(help_text="Years of experience")
    resume_text = models.TextField(blank=True, null=True, help_text="Resume content pasted manually")
    resume_file = models.FileField(upload_to='resumes/', blank=True, null=True)
    match_percentage = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    ai_feedback = models.TextField(blank=True, null=True)
    ai_questions = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.candidate_id})"

    class Meta:
        ordering = ['-match_percentage']


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Leave', 'Leave'),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.employee.name} - {self.date} - {self.status}"

    class Meta:
        unique_together = ['employee', 'date']
        ordering = ['-date']
