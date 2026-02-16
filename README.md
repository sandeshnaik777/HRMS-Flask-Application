# HRMS - Human Resource Management System

## 📋 Project Overview

Welcome to **HRMS** - A complete Human Resource Management System built with Flask! 

This is a beginner-friendly web application that demonstrates core HR management functionalities including:
- 👥 **Employee Management** - Add, update, view and delete employee records
- ⏰ **Attendance Tracking** - Mark check-in and check-out times
- 📊 **Reports & Analytics** - View employee distribution by department
- 💻 **User-Friendly Interface** - Modern, responsive web interface

## 🎯 Features

### ✅ Employee Management
- Add new employees with complete information (name, email, phone, address, designation, department, salary)
- View all employees in grid and table formats
- View detailed employee profile with attendance history
- Update employee information
- Delete employee records
- Search and filter employees

### ✅ Attendance Tracking
- Mark attendance with check-in time (in-time)
- Mark attendance with check-out time (out-time)
- View attendance records for specific employee
- Track attendance history (last 30 days)
- View attendance status (present, absent, half-day, leave)
- Calculate working hours from check-in and check-out times

### ✅ Reports & Analytics
- Department-wise employee distribution
- Visual charts (bar chart and pie chart)
- Employee count statistics
- Attendance summary reports
- Department performance metrics

### ✅ User Interface
- Beautiful, modern dashboard
- Responsive design (works on desktop, tablet, mobile)
- Interactive forms with validation
- Alert messages for user feedback
- Navigation menu for easy access

## 🛠️ Technology Stack

- **Backend**: Python Flask 2.3.3
- **Database**: SQLite (File-based, no setup needed)
- **Frontend**: HTML, CSS, JavaScript
- **Charts**: Chart.js for data visualization
- **ORM**: SQLAlchemy for database operations

## 📦 Installation & Setup

### Step 1: Clone/Download Project
```bash
# Navigate to your project folder
cd "D:\Flask App"  # or your project location
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv hrms_env

# Activate virtual environment
hrms_env\Scripts\activate
```

### Step 3: Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt
```

## 🚀 Running the Application

### Start the Flask Development Server
```bash
# Make sure virtual environment is activated
python run.py
```

### Access the Application
- Open your web browser
- Go to: **http://localhost:5000**
- You should see the HRMS welcome page

## 📂 Project Structure

```
Flask App/
│
├── app/
│   ├── __init__.py              # Flask app initialization and configuration
│   ├── models.py                # Database models (Employee, Attendance)
│   ├── routes.py                # All routes and API endpoints
│   │
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css        # Main stylesheet
│   │   └── js/
│   │       └── main.js          # JavaScript functionality
│   │
│   └── templates/
│       ├── base.html            # Base template for all pages
│       ├── index.html           # Home page
│       ├── employees.html       # Employees list page
│       ├── employee_detail.html # Single employee detail page
│       └── reports.html         # Reports and analytics page
│
├── instance/
│   └── hrms.db                  # SQLite database (created automatically)
│
├── run.py                       # Main entry point to run the app
├── requirements.txt             # Python package dependencies
└── README.md                    # This file
```

## 📖 Usage Guide

### Adding an Employee

1. Go to Home page (/)
2. Scroll to "Add New Employee" section
3. Fill in the employee details:
   - Full Name
   - Email (must be unique)
   - Phone Number
   - Address
   - Designation (job title)
   - Department (select from dropdown)
   - Salary
   - Date of Joining
4. Click "Add Employee" button
5. Success message will appear

### Viewing Employees

1. Go to Employees page (/employees)
2. See all employees in card format or table format
3. Click "View" to see detailed profile
4. Click "Delete" to remove employee

### Marking Attendance

1. Go to specific employee detail page
2. Mark check-in time (click check-in button)
3. Mark check-out time (click check-out button)
4. View attendance history in the table

### Viewing Reports

1. Go to Reports page (/reports)
2. See department-wise employee distribution
3. View charts (bar chart and pie chart)
4. See employee count statistics

## 🔗 API Endpoints

### Employee Management
- `POST /api/employee/create` - Create new employee
- `GET /api/employee/list` - Get all employees
- `GET /api/employee/<id>` - Get specific employee
- `PUT /api/employee/<id>/update` - Update employee
- `DELETE /api/employee/<id>/delete` - Delete employee

### Attendance Tracking
- `POST /api/attendance/checkin` - Mark check-in
- `POST /api/attendance/checkout` - Mark check-out
- `GET /api/attendance/<employee_id>` - Get attendance records
- `GET /api/attendance/date/<date>` - Get attendance by date

### Reports
- `GET /api/report/department-wise` - Department-wise report
- `GET /api/report/attendance-summary` - Attendance summary

## 🗄️ Database Schema

### Employee Table
```sql
CREATE TABLE employee (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    phone VARCHAR(15) NOT NULL,
    address VARCHAR(255) NOT NULL,
    designation VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL,
    date_of_joining DATETIME,
    salary FLOAT NOT NULL,
    status VARCHAR(20) DEFAULT 'active',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Attendance Table
```sql
CREATE TABLE attendance (
    id INTEGER PRIMARY KEY,
    employee_id INTEGER NOT NULL,
    attendance_date DATE NOT NULL,
    in_time DATETIME,
    out_time DATETIME,
    status VARCHAR(20) DEFAULT 'absent',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(employee_id) REFERENCES employee(id)
);
```

## 🎨 Features Details

### Dashboard
- Quick statistics cards showing:
  - Total employees count
  - Total departments count
  - Today's attendance count
  - Absent employees count
- Feature overview section
- Quick add employee form
- Links to other pages

### Employee Management
- Add employees with validation
- View employees in grid or table format
- See employee details including:
  - Personal information
  - Contact details
  - Designation and department
  - Salary and joining date
- Attendance records for the employee

### Attendance System
- Mark check-in time (arrival)
- Mark check-out time (departure)
- Calculate working hours
- View attendance history
- Filter by date range
- Attendance status badges

### Reporting
- Department-wise analysis
- Visual charts (bar and pie)
- Statistics and metrics
- Recommendations and insights

## 🔐 Security Notes

- This is a local application (not deployed)
- Use for learning and development only
- Email and phone fields are basic text storage
- No authentication implemented (anyone can access)
- For production, add: password hashing, user authentication, HTTPS

## ⚙️ Configuration

Edit configuration in `app/__init__.py`:

```python
# Database location
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instance/hrms.db'

# Secret key (change for production)
app.config['SECRET_KEY'] = 'hrms-secret-key-2026-simple'

# Debug mode (change to False in production)
app.run(debug=True)
```

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
# Install dependencies
pip install -r requirements.txt
```

### "Port 5000 already in use"
```bash
# Use different port
python -c "from app import create_app; create_app().run(port=5001)"
```

### "Database connection error"
```bash
# Delete instance/hrms.db file and restart app
# Database will be recreated automatically
```

### Templates not loading
- Make sure you're running from project root directory
- Check that `app/templates/` folder exists with all HTML files

## 📝 Code Comments

The entire codebase includes:
- ✅ Function docstrings explaining purpose, parameters, and returns
- ✅ Class docstrings with attribute descriptions
- ✅ Inline comments for complex logic
- ✅ Clear variable and function naming
- ✅ Organized code structure for readability

Example from code:
```python
def create_employee(employeeData):
    """
    Create new employee via API.
    
    Send employee data to backend and create new record.
    
    @param {object} employeeData - Employee information
    """
    try:
        const response = await apiRequest('/api/employee/create', 'POST', employeeData);
        showAlert('Employee created successfully!', 'success');
    except error:
        console.error('Error creating employee:', error);
```

## 📈 Future Enhancements

Potential features to add:
- User authentication and login
- Email notifications
- File uploads (employee photo, documents)
- Advanced filtering and search
- Export to PDF/Excel
- Performance reviews
- Leave management
- Salary management
- Mobile app version
- Dark mode theme

## 👨‍💻 Developer Information

**Developed by**: Sandesh Naik  
**Email**: sandeshnaik525@gmail.com  
**GitHub**: sandeshnaik777  
**Version**: 1.0  
**Date**: February 2026

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Support & Contact

For issues, questions, or suggestions:
- Email: sandeshnaik525@gmail.com
- GitHub: https://github.com/sandeshnaik777

## ✨ Key Highlights

✅ **Simple & Easy to Use** - Intuitive interface for simple workflow  
✅ **Well Documented** - Comments and docstrings throughout code  
✅ **Responsive Design** - Works on all devices  
✅ **Interactive UI** - Beautiful modern interface with charts  
✅ **Complete Features** - Employee management, attendance, and reports  
✅ **Local Deployment** - No hosting needed, run locally  
✅ **Educational** - Great learning project for Flask beginners  
✅ **Extensible** - Easy to add more features later  

---

**Happy Coding! 🎉**

For a quick start:
1. Install requirements: `pip install -r requirements.txt`
2. Run the app: `python run.py`
3. Open: `http://localhost:5000`
4. Start managing employees!
