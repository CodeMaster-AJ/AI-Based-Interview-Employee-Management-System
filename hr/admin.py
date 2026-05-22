from django.contrib import admin
from .models import Employee, Candidate, Attendance


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'name', 'department', 'salary', 'experience', 'created_at']
    search_fields = ['employee_id', 'name', 'department', 'skills']
    list_filter = ['department']
    ordering = ['-created_at']


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ['candidate_id', 'name', 'email', 'job_role', 'match_percentage', 'status', 'created_at']
    search_fields = ['candidate_id', 'name', 'email', 'job_role', 'skills']
    list_filter = ['status', 'job_role']
    ordering = ['-match_percentage']
    readonly_fields = ['match_percentage', 'status', 'ai_feedback', 'ai_questions']


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['employee', 'date', 'status']
    search_fields = ['employee__name', 'employee__employee_id']
    list_filter = ['status', 'date']
    ordering = ['-date']
