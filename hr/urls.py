from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.employee_add, name='employee_add'),
    path('employees/<int:id>/', views.employee_detail, name='employee_detail'),
    path('employees/<int:id>/edit/', views.employee_edit, name='employee_edit'),
    path('employees/<int:id>/delete/', views.employee_delete, name='employee_delete'),

    path('candidates/', views.candidate_list, name='candidate_list'),
    path('candidates/add/', views.candidate_add, name='candidate_add'),
    path('candidates/<int:id>/', views.candidate_detail, name='candidate_detail'),
    path('candidates/<int:id>/edit/', views.candidate_edit, name='candidate_edit'),
    path('candidates/<int:id>/delete/', views.candidate_delete, name='candidate_delete'),
    path('candidates/<int:id>/generate-feedback/', views.generate_feedback, name='generate_feedback'),
    path('candidates/<int:id>/generate-questions/', views.generate_questions, name='generate_questions'),

    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/add/', views.attendance_add, name='attendance_add'),

    path('reports/', views.reports, name='reports'),
    path('reports/employees/', views.export_employees_csv, name='export_employees_csv'),
    path('reports/candidates/', views.export_candidates_csv, name='export_candidates_csv'),
    path('reports/attendance/', views.export_attendance_csv, name='export_attendance_csv'),
    path('reports/shortlisted/', views.export_shortlisted_csv, name='export_shortlisted_csv'),
]
