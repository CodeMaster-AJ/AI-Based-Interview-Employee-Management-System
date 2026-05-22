import csv
from django.db import models
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Employee, Candidate, Attendance
from .forms import EmployeeForm, CandidateForm, AttendanceForm
from .skill_matcher import calculate_match, get_status_from_match
from . import ai_utils


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'hr/login.html')


@login_required
def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    total_employees = Employee.objects.count()
    total_candidates = Candidate.objects.count()
    shortlisted = Candidate.objects.filter(status='Shortlisted').count()
    selected = Candidate.objects.filter(status='Selected').count()
    attendance_count = Attendance.objects.count()

    recent_candidates = Candidate.objects.order_by('-created_at')[:5]
    recent_employees = Employee.objects.order_by('-created_at')[:5]

    context = {
        'total_employees': total_employees,
        'total_candidates': total_candidates,
        'shortlisted': shortlisted,
        'selected': selected,
        'attendance_count': attendance_count,
        'recent_candidates': recent_candidates,
        'recent_employees': recent_employees,
    }
    return render(request, 'hr/dashboard.html', context)


@login_required
def employee_list(request):
    query = request.GET.get('q', '')
    employees = Employee.objects.all()
    if query:
        employees = employees.filter(
            models.Q(name__icontains=query) |
            models.Q(employee_id__icontains=query) |
            models.Q(department__icontains=query) |
            models.Q(skills__icontains=query)
        )
    return render(request, 'hr/employee_list.html', {'employees': employees, 'query': query})


@login_required
def employee_add(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee added successfully.')
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'hr/employee_form.html', {'form': form, 'title': 'Add Employee'})


@login_required
def employee_detail(request, id):
    employee = get_object_or_404(Employee, id=id)
    return render(request, 'hr/employee_detail.html', {'employee': employee})


@login_required
def employee_edit(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, 'Employee updated successfully.')
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'hr/employee_form.html', {'form': form, 'title': 'Edit Employee'})


@login_required
def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        employee.delete()
        messages.success(request, 'Employee deleted successfully.')
        return redirect('employee_list')
    return render(request, 'hr/confirm_delete.html', {'obj': employee, 'type': 'Employee'})


@login_required
def candidate_list(request):
    query = request.GET.get('q', '')
    candidates = Candidate.objects.all()
    if query:
        candidates = candidates.filter(
            models.Q(name__icontains=query) |
            models.Q(candidate_id__icontains=query) |
            models.Q(job_role__icontains=query) |
            models.Q(skills__icontains=query) |
            models.Q(status__icontains=query)
        )
    return render(request, 'hr/candidate_list.html', {'candidates': candidates, 'query': query})


@login_required
def candidate_add(request):
    if request.method == 'POST':
        form = CandidateForm(request.POST, request.FILES)
        if form.is_valid():
            candidate = form.save(commit=False)

            match_percentage, matched, missing = calculate_match(candidate.job_role, candidate.skills)
            candidate.match_percentage = match_percentage
            candidate.status = get_status_from_match(match_percentage)

            candidate.save()

            messages.success(
                request,
                f'Candidate added successfully. Match: {match_percentage}%, Status: {candidate.status}'
            )
            return redirect('candidate_list')
    else:
        form = CandidateForm()
    return render(request, 'hr/candidate_form.html', {'form': form, 'title': 'Add Candidate'})


@login_required
def candidate_detail(request, id):
    candidate = get_object_or_404(Candidate, id=id)
    _, matched, missing = calculate_match(candidate.job_role, candidate.skills)
    context = {
        'candidate': candidate,
        'matched_skills': matched,
        'missing_skills': missing,
    }
    return render(request, 'hr/candidate_detail.html', context)


@login_required
def candidate_edit(request, id):
    candidate = get_object_or_404(Candidate, id=id)
    if request.method == 'POST':
        form = CandidateForm(request.POST, request.FILES, instance=candidate)
        if form.is_valid():
            c = form.save(commit=False)

            match_percentage, matched, missing = calculate_match(c.job_role, c.skills)
            c.match_percentage = match_percentage
            c.status = get_status_from_match(match_percentage)

            c.save()

            messages.success(request, 'Candidate updated successfully.')
            return redirect('candidate_list')
    else:
        form = CandidateForm(instance=candidate)
    return render(request, 'hr/candidate_form.html', {'form': form, 'title': 'Edit Candidate'})


@login_required
def candidate_delete(request, id):
    candidate = get_object_or_404(Candidate, id=id)
    if request.method == 'POST':
        candidate.delete()
        messages.success(request, 'Candidate deleted successfully.')
        return redirect('candidate_list')
    return render(request, 'hr/confirm_delete.html', {'obj': candidate, 'type': 'Candidate'})


@login_required
def generate_feedback(request, id):
    candidate = get_object_or_404(Candidate, id=id)
    feedback = ai_utils.generate_feedback(candidate)
    candidate.ai_feedback = feedback
    candidate.save()
    messages.success(request, 'AI Feedback generated successfully.')
    return redirect('candidate_detail', id=id)


@login_required
def generate_questions(request, id):
    candidate = get_object_or_404(Candidate, id=id)
    questions = ai_utils.generate_interview_questions(candidate)
    candidate.ai_questions = questions
    candidate.save()
    messages.success(request, 'Interview questions generated successfully.')
    return redirect('candidate_detail', id=id)


@login_required
def attendance_list(request):
    attendances = Attendance.objects.select_related('employee').all()
    return render(request, 'hr/attendance_list.html', {'attendances': attendances})


@login_required
def attendance_add(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Attendance marked successfully.')
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'hr/attendance_form.html', {'form': form})


@login_required
def reports(request):
    return render(request, 'hr/reports.html')


def export_csv(queryset, filename, field_names, field_labels):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'

    writer = csv.writer(response)
    writer.writerow(field_labels)
    for obj in queryset:
        row = [getattr(obj, field) for field in field_names]
        writer.writerow(row)
    return response


@login_required
def export_employees_csv(request):
    employees = Employee.objects.all()
    field_names = ['employee_id', 'name', 'department', 'skills', 'salary', 'experience', 'created_at']
    field_labels = ['Employee ID', 'Name', 'Department', 'Skills', 'Salary', 'Experience', 'Created At']
    return export_csv(employees, 'employees.csv', field_names, field_labels)


@login_required
def export_candidates_csv(request):
    candidates = Candidate.objects.all()
    field_names = ['candidate_id', 'name', 'email', 'phone', 'job_role', 'skills', 'experience', 'match_percentage', 'status', 'created_at']
    field_labels = ['Candidate ID', 'Name', 'Email', 'Phone', 'Job Role', 'Skills', 'Experience', 'Match %', 'Status', 'Created At']
    return export_csv(candidates, 'candidates.csv', field_names, field_labels)


@login_required
def export_attendance_csv(request):
    attendances = Attendance.objects.select_related('employee').all()
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="attendance.csv"'

    writer = csv.writer(response)
    writer.writerow(['Employee ID', 'Employee Name', 'Date', 'Status'])
    for a in attendances:
        writer.writerow([a.employee.employee_id, a.employee.name, a.date, a.status])
    return response


@login_required
def export_shortlisted_csv(request):
    candidates = Candidate.objects.filter(status='Shortlisted')
    field_names = ['candidate_id', 'name', 'email', 'phone', 'job_role', 'skills', 'experience', 'match_percentage', 'created_at']
    field_labels = ['Candidate ID', 'Name', 'Email', 'Phone', 'Job Role', 'Skills', 'Experience', 'Match %', 'Created At']
    return export_csv(candidates, 'shortlisted_candidates.csv', field_names, field_labels)
