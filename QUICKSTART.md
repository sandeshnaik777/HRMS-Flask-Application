"""
QUICK START GUIDE - HRMS Flask Application

This file provides quick steps to get the HRMS application running.
Follow these steps to start the application locally.
"""

# ============================================================================
# QUICK START GUIDE
# ============================================================================

# Step 1: Install Python (if not already installed)
# Download from: https://www.python.org/downloads/
# Make sure to add Python to PATH during installation

# Step 2: Navigate to project directory
cd "c:\Users\sande\Flask App"

# Step 3: Create Virtual Environment (Optional but Recommended)
python -m venv hrms_env
hrms_env\Scripts\activate

# Step 4: Install Required Packages
pip install -r requirements.txt

# Step 5: Run the Application
python run.py

# Step 6: Open in Browser
# Go to: http://localhost:5000
# You should see the HRMS welcome page

# ============================================================================
# IF YOU ENCOUNTER ISSUES
# ============================================================================

# Issue: "python command not found"
# Solution: Make sure Python is installed and added to PATH
#          Try: python --version

# Issue: "pip install not working"
# Solution: First activate virtual environment
#          Then: pip install -r requirements.txt

# Issue: "Port 5000 already in use"
# Solution: Stop other services using port 5000
#          Or use different port: python -c "from app import create_app; create_app().run(port=5001)"

# Issue: "ModuleNotFoundError: No module named 'flask'"
# Solution: Make sure virtual environment is activated
#          Then install packages: pip install -r requirements.txt

# ============================================================================
# FEATURES AVAILABLE
# ============================================================================

✅ HOME PAGE (http://localhost:5000/)
   - Welcome dashboard with statistics
   - Quick employee addition form
   - Feature overview

✅ EMPLOYEES PAGE (http://localhost:5000/employees)
   - View all employees in grid format
   - View all employees in table format
   - Click "View" to see employee details
   - Delete employee records
   - Attendance history for each employee

✅ EMPLOYEE DETAIL PAGE (http://localhost:5000/employee/<id>)
   - View complete employee information
   - View attendance records (last 30 days)
   - See attendance statistics
   - Check check-in and check-out times
   - Calculate working hours

✅ REPORTS PAGE (http://localhost:5000/reports)
   - Department-wise employee distribution
   - Visual charts (bar chart and pie chart)
   - Employee count statistics
   - Department performance insights
   - Recommendations

✅ API ENDPOINTS
   - All endpoints documented in README.md
   - Can be tested with Postman or similar tools

# ============================================================================
# FIRST TIME SETUP CHECKLIST
# ============================================================================

□ Install Python 3.10 or later
□ Clone/Download the project
□ Create virtual environment
□ Install dependencies (pip install -r requirements.txt)
□ Run the app (python run.py)
□ Open http://localhost:5000 in browser
□ Add your first employee
□ Mark attendance
□ View reports

# ============================================================================
# PROJECT FILES EXPLANATION
# ============================================================================

run.py
    - Main file to start the application
    - Run this file to start Flask server

app/__init__.py
    - Flask app initialization
    - Database configuration
    - Blueprint registration

app/models.py
    - Database models (Employee and Attendance)
    - SQLAlchemy ORM definitions
    - Model relationships

app/routes.py
    - All web routes (pages)
    - All API endpoints
    - Business logic

app/static/css/style.css
    - Main stylesheet
    - All CSS styling for the application
    - Responsive design

app/static/js/main.js
    - JavaScript functionality
    - Form handling
    - API calls
    - Chart initialization

app/templates/base.html
    - Base template
    - Navigation bar
    - Footer
    - JavaScript includes

app/templates/index.html
    - Home page
    - Dashboard
    - Quick statistics
    - Add employee form

app/templates/employees.html
    - Employees list page
    - Card view and table view
    - Employee search and actions

app/templates/employee_detail.html
    - Single employee detail page
    - Complete employee information
    - Attendance records
    - Employee statistics

app/templates/reports.html
    - Reports and analytics page
    - Department distribution charts
    - Statistics and insights

requirements.txt
    - Python package dependencies
    - Install using: pip install -r requirements.txt

README.md
    - Complete project documentation
    - Installation guide
    - Usage guide
    - API endpoints
    - Database schema

.gitignore
    - Git configuration
    - Files and folders to ignore in git

# ============================================================================
# HOW TO USE THE APPLICATION
# ============================================================================

1. ADDING AN EMPLOYEE:
   - Go to home page (/)
   - Scroll to "Add New Employee" section
   - Fill in all required fields
   - Click "Add Employee" button
   - You will see success message

2. VIEWING EMPLOYEES:
   - Go to /employees page
   - See all employees in card or table format
   - Click employee card to see details
   - Or click "View" button for details

3. MARKING ATTENDANCE:
   - Go to employee detail page
   - Scroll to attendance section
   - Mark check-in time (clicking button will record current time)
   - Mark check-out time (clicking button will record current time)
   - See attendance history below

4. VIEWING REPORTS:
   - Go to /reports page
   - See department-wise distribution
   - View bar chart and pie chart
   - See employee count statistics

# ============================================================================
# STOPPING THE APPLICATION
# ============================================================================

To stop the Flask server:
- Press Ctrl + C in the terminal where the server is running
- This will stop the development server

# ============================================================================
# NEED HELP?
# ============================================================================

Check README.md for:
- Complete installation guide
- Detailed feature explanation
- API endpoint documentation
- Database schema
- Troubleshooting guide
- Future enhancement ideas

Contact: Sandesh Naik (sandeshnaik525@gmail.com)
