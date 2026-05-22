# AI-Based Interview & Employee Management System

> **Status: 🚧 Under Development** — This project is actively being built and improved. Features may be added or changed.

A Django-based web application for HR management with AI-powered resume analysis and interview question generation using OpenRouter API.

## Features

### Employee Management
- Add, edit, delete, and view employees
- Search employees by name, ID, department, or skills
- Track employee details: ID, name, department, skills, salary, experience

### Candidate & Interview Management
- Full CRUD operations for candidates
- Upload resume files or paste resume text
- Auto-calculate skill match percentage based on job role
- Auto-set candidate status (Shortlisted/Pending/Rejected) based on match percentage
- Rank candidates by match percentage
- View matched and missing skills for each candidate

### AI-Powered Features (OpenRouter API)
- Generate AI feedback on candidate resumes
- Generate interview questions for candidates
- Skill improvement suggestions (via AI feedback)
- Graceful fallback if API key is not configured

### Attendance Management
- Mark attendance (Present/Absent/Leave)
- Prevent duplicate attendance entries
- View attendance records

### Dashboard
- Overview cards: Total Employees, Candidates, Shortlisted, Selected, Attendance
- Recent candidates and employees widgets

### Reports
- Export Employees CSV
- Export Candidates CSV
- Export Attendance CSV
- Export Shortlisted Candidates CSV

### Admin Panel
- Django admin for managing all records
- Search, filter, and sort employees, candidates, and attendance

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| Django | Web framework |
| SQLite | Database |
| Django Templates | Frontend rendering |
| Bootstrap 5 CDN | UI styling |
| OpenRouter API | AI features (resume feedback, interview questions) |
| python-dotenv | Environment variable management |
| requests | API calls |

## Project Structure

```
ai_hr_management/
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
├── ai_hr_management/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── hr/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── ai_utils.py
│   ├── skill_matcher.py
│   ├── static/
│   │   └── hr/
│   │       └── style.css
│   └── templates/
│       └── hr/
│           ├── base.html
│           ├── login.html
│           ├── dashboard.html
│           ├── employee_list.html
│           ├── employee_form.html
│           ├── employee_detail.html
│           ├── candidate_list.html
│           ├── candidate_form.html
│           ├── candidate_detail.html
│           ├── attendance_list.html
│           ├── attendance_form.html
│           ├── reports.html
│           └── confirm_delete.html
└── media/
    └── resumes/ (uploaded resume files)
```

## Screens / Pages

| Page | URL | Description |
|------|-----|-------------|
| Login | `/login/` | Admin login page |
| Dashboard | `/` | Overview with stats cards |
| Employee List | `/employees/` | List all employees with search |
| Add Employee | `/employees/add/` | Form to add new employee |
| Employee Detail | `/employees/<id>/` | View employee details |
| Edit Employee | `/employees/<id>/edit/` | Edit employee form |
| Delete Employee | `/employees/<id>/delete/` | Confirm delete employee |
| Candidate List | `/candidates/` | List all candidates with search |
| Add Candidate | `/candidates/add/` | Form to add new candidate |
| Candidate Detail | `/candidates/<id>/` | View candidate with skill analysis & AI actions |
| Edit Candidate | `/candidates/<id>/edit/` | Edit candidate form |
| Delete Candidate | `/candidates/<id>/delete/` | Confirm delete candidate |
| Attendance List | `/attendance/` | View all attendance records |
| Mark Attendance | `/attendance/add/` | Form to mark attendance |
| Reports | `/reports/` | CSV export buttons |
| Admin Panel | `/admin/` | Django admin interface |

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Extract the Project

```bash
cd ai_hr_management
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Then edit `.env` and add your OpenRouter API key:

```
OPENROUTER_API_KEY=your_actual_api_key_here
OPENROUTER_MODEL=mistralai/mistral-7b-instruct:free
```

> **Note:** Get your free API key from https://openrouter.ai/keys

### Step 6: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Enter username, email, and password when prompted.

### Step 8: Run the Server

```bash
python manage.py runserver
```

### Step 9: Open the Application

Visit http://127.0.0.1:8000/ in your browser.

## Usage

### Accessing Admin Panel

1. Go to http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Manage Employees, Candidates, and Attendance

### Using AI Features

1. Go to **Candidates** page
2. Click **View** on any candidate
3. In the right sidebar, click:
   - **Generate AI Feedback** - Get AI analysis of the candidate's resume
   - **Generate Interview Questions** - Get AI-generated interview questions
4. Results appear at the bottom of the page

> **Note:** If OpenRouter API key is not configured, the system shows a friendly message instead of crashing.

### Exporting Reports

1. Go to **Reports** page
2. Click any export button to download CSV:
   - Employees CSV
   - Candidates CSV
   - Attendance CSV
   - Shortlisted Candidates CSV

## How OpenRouter AI Works

1. The system uses OpenRouter API (https://openrouter.ai/) to access AI models
2. It sends prompts with candidate details to the AI model
3. The AI generates feedback or interview questions based on the prompt
4. The response is saved to the candidate's record
5. Default model is `mistralai/mistral-7b-instruct:free` (free tier)
6. You can change the model in `.env` file to any model supported by OpenRouter

### Skill Matching Logic

The system compares candidate skills with required skills for each job role:

| Job Role | Required Skills |
|----------|----------------|
| Python Developer | Python, Django, SQL, API, Git |
| Frontend Developer | HTML, CSS, JavaScript, React, API |
| Data Analyst | Python, Excel, SQL, Pandas, Visualization |
| Java Developer | Java, Spring, SQL, OOPs, API |
| Full Stack Developer | Python, Django, JavaScript, React, SQL, API |

**Status Rules:**
- Match >= 70%: **Shortlisted**
- Match >= 40% and < 70%: **Pending**
- Match < 40%: **Rejected**

### CSV Reports

All CSV exports include headers and can be opened in:
- Microsoft Excel
- Google Sheets
- Apple Numbers
- Any text editor

## Future Improvements

- Email notifications for shortlisted candidates
- Calendar view for attendance
- Bulk import employees/candidates from Excel
- Advanced filtering and sorting
- Interview scheduling with calendar integration
- Employee performance tracking
- Password reset functionality
- Multiple user roles (HR, Manager, Interviewer)

## Submission Checklist

- [x] Django project with SQLite
- [x] Authentication (login/logout)
- [x] Dashboard with stats
- [x] Employee CRUD with search
- [x] Candidate CRUD with search
- [x] Skill matching system
- [x] AI resume feedback (OpenRouter)
- [x] AI interview questions (OpenRouter)
- [x] Attendance management with duplicate prevention
- [x] CSV report exports
- [x] Django admin panel
- [x] Bootstrap 5 UI
- [x] Responsive design
- [x] Form validation
- [x] Messages framework
- [x] Clean code structure
- [x] Professional README
- [x] .env.example included
- [x] requirements.txt included

## Demo Video Points

1. **Introduction** - Project overview and tech stack (30 sec)
2. **Login** - Show admin login page (15 sec)
3. **Dashboard** - Show stats and widgets (20 sec)
4. **Add Employee** - Create a new employee (30 sec)
5. **View/Edit Employee** - Show employee details and edit (20 sec)
6. **Add Candidate** - Add a candidate with skills (30 sec)
7. **Candidate Detail** - Show skill analysis, match %, AI features (30 sec)
8. **AI Feedback** - Generate and show AI feedback (20 sec)
9. **AI Questions** - Generate and show interview questions (20 sec)
10. **Attendance** - Mark and view attendance (20 sec)
11. **Reports** - Export CSV files (15 sec)
12. **Admin Panel** - Show Django admin interface (20 sec)
13. **Conclusion** - Summary and key takeaways (15 sec)

## Screenshots

| Dashboard | Login Page |
|-----------|------------|
| ![Dashboard](screenshots/dashboard.png) | ![Login](screenshots/login.png) |

---

**Built with Django & OpenRouter AI**
