"""
Routes and API Endpoints Module

This file contain all Flask routes and API endpoints for HRMS system.
Include employee management, attendance tracking, and reporting routes.
"""

from flask import Blueprint, request, render_template, jsonify, redirect, url_for
from app import db
from app.models import Employee, Attendance
from datetime import datetime, timedelta
import json

# Create blueprints for main routes and API endpoints
main_bp = Blueprint('main', __name__)
api_bp = Blueprint('api', __name__)


# ============================================================================
# MAIN ROUTES (Web Pages)
# ============================================================================

@main_bp.route('/')
def home():
    """
    Home page route - Display welcome page with overview.
    
    Returns:
        Rendered home template with employee and attendance info
    """
    # Get total employee count
    total_employees = Employee.query.count()
    
    # Get total departments count
    departments = db.session.query(Employee.department).distinct().count()
    
    # Get today attendance status
    today = datetime.now().date()
    today_attendance = Attendance.query.filter(
        Attendance.attendance_date == today
    ).count()
    
    # Return home template with data
    return render_template('index.html', 
                         total_employees=total_employees,
                         total_departments=departments,
                         today_attendance=today_attendance)


@main_bp.route('/employees')
def employees_list():
    """
    Display all employees - Show list of all registered employees.
    
    Returns:
        Rendered employees list template with employee data
    """
    # Fetch all employees from database
    all_employees = Employee.query.all()
    
    # Return employees template
    return render_template('employees.html', employees=all_employees)


@main_bp.route('/employee/<int:employee_id>')
def employee_detail(employee_id):
    """
    Display single employee details - Show detailed info and attendance.
    
    Args:
        employee_id (int): ID of employee to display
    
    Returns:
        Rendered employee detail template or 404 error
    """
    # Query employee by ID
    employee = Employee.query.get_or_404(employee_id)
    
    # Get attendance records for this employee (last 30 days)
    thirty_days_ago = datetime.now().date() - timedelta(days=30)
    attendance_records = Attendance.query.filter(
        Attendance.employee_id == employee_id,
        Attendance.attendance_date >= thirty_days_ago
    ).order_by(Attendance.attendance_date.desc()).all()
    
    # Return employee detail template
    return render_template('employee_detail.html', 
                         employee=employee,
                         attendance_records=attendance_records)


@main_bp.route('/attendance')
def attendance():
    """
    Display attendance management page - Track check-in/check-out and generate reports.
    
    Returns:
        Rendered attendance template
    """
    return render_template('attendance.html')


@main_bp.route('/reports')
def reports():
    """
    Display department-wise employee report - Show employee count by department.
    
    Returns:
        Rendered reports template with department statistics
    """
    # Get all departments with employee count
    department_data = db.session.query(
        Employee.department,
        db.func.count(Employee.id).label('count')
    ).group_by(Employee.department).all()
    
    # Convert to dictionary for charts
    departments_list = [dept[0] for dept in department_data]
    employee_counts = [dept[1] for dept in department_data]
    
    # Create paired list for template (fixes Jinja2 zip issue)
    department_pairs = list(zip(departments_list, employee_counts))
    
    # Calculate total with safety check
    total = sum(employee_counts) if employee_counts else 0
    
    # Calculate max count (fixes Jinja2 max issue)
    max_count = max(employee_counts) if employee_counts else 0
    
    # Find the largest department
    largest_dept = ''
    if employee_counts and max_count > 0:
        max_index = employee_counts.index(max_count)
        largest_dept = departments_list[max_index]
    
    # Return reports template
    return render_template('reports.html',
                         departments=departments_list,
                         counts=employee_counts,
                         department_pairs=department_pairs,
                         total=total,
                         max_count=max_count,
                         largest_dept=largest_dept)


# ============================================================================
# API ENDPOINTS - EMPLOYEE MANAGEMENT
# ============================================================================

@api_bp.route('/employee/create', methods=['POST'])
def create_employee():
    """
    API endpoint to create new employee record.
    
    Expected JSON data:
        - name (str): Employee full name
        - email (str): Email address (must be unique)
        - phone (str): Phone number
        - address (str): Residential address
        - designation (str): Job position
        - department (str): Department name
        - salary (float): Monthly salary
        - date_of_joining (str): Joining date (YYYY-MM-DD format)
    
    Returns:
        JSON response with created employee data or error message
    """
    try:
        # Get JSON data from request
        data = request.json
        
        # Validate required fields present
        required_fields = ['name', 'email', 'phone', 'address', 'designation', 
                          'department', 'salary', 'date_of_joining']
        
        # Check all required fields are present
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Validate and sanitize inputs
        # Check name is not empty and not too long
        if not str(data['name']).strip():
            return jsonify({'error': 'Name cannot be empty'}), 400
        if len(str(data['name'])) > 100:
            return jsonify({'error': 'Name cannot exceed 100 characters'}), 400
        
        # Check email format
        if '@' not in str(data['email']) or '.' not in str(data['email']):
            return jsonify({'error': 'Invalid email format'}), 400
        if len(str(data['email'])) > 120:
            return jsonify({'error': 'Email cannot exceed 120 characters'}), 400
        
        # Validate phone number - ONLY allow digits (0-9), must be 7-15 digits
        phone_str = str(data['phone']).strip()
        if not phone_str.isdigit():
            return jsonify({'error': 'Phone number must contain only digits (0-9). No letters or special characters allowed'}), 400
        if len(phone_str) < 7 or len(phone_str) > 15:
            return jsonify({'error': 'Phone number must be between 7 and 15 digits'}), 400
        
        # Check address is not empty
        if not str(data['address']).strip():
            return jsonify({'error': 'Address cannot be empty'}), 400
        if len(str(data['address'])) > 255:
            return jsonify({'error': 'Address cannot exceed 255 characters'}), 400
        
        # Check designation is not empty
        if not str(data['designation']).strip():
            return jsonify({'error': 'Designation cannot be empty'}), 400
        if len(str(data['designation'])) > 100:
            return jsonify({'error': 'Designation cannot exceed 100 characters'}), 400
        
        # Check department is not empty
        if not str(data['department']).strip():
            return jsonify({'error': 'Department cannot be empty'}), 400
        if len(str(data['department'])) > 100:
            return jsonify({'error': 'Department cannot exceed 100 characters'}), 400
        
        # Validate salary is positive number
        try:
            salary_value = float(data['salary'])
            if salary_value <= 0:
                return jsonify({'error': 'Salary must be greater than 0'}), 400
        except (ValueError, TypeError):
            return jsonify({'error': 'Salary must be a valid number'}), 400
        
        # Check if email already exist
        existing_employee = Employee.query.filter_by(email=data['email']).first()
        if existing_employee:
            return jsonify({'error': 'Email already exist in system'}), 400
        
        # Parse joining date
        joining_date = datetime.strptime(data['date_of_joining'], '%Y-%m-%d')
        
        # Create new employee object
        new_employee = Employee(
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            address=data['address'],
            designation=data['designation'],
            department=data['department'],
            salary=float(data['salary']),
            date_of_joining=joining_date
        )
        
        # Add to database and commit
        db.session.add(new_employee)
        db.session.commit()
        
        # Return success response with created employee data
        return jsonify({
            'success': True,
            'message': 'Employee created successfully',
            'data': new_employee.to_dict()
        }), 201
        
    except ValueError as ve:
        return jsonify({'error': f'Invalid data format: {str(ve)}'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error creating employee: {str(e)}'}), 500


@api_bp.route('/employee/list', methods=['GET'])
def list_employees():
    """
    API endpoint to retrieve all employees.
    
    Returns:
        JSON response with list of all employees
    """
    try:
        # Query all employees
        all_employees = Employee.query.all()
        
        # Convert to list of dictionaries
        employees_data = [emp.to_dict() for emp in all_employees]
        
        # Return success response
        return jsonify({
            'success': True,
            'total': len(employees_data),
            'data': employees_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Error fetching employees: {str(e)}'}), 500


@api_bp.route('/employee/<int:employee_id>', methods=['GET'])
def get_employee(employee_id):
    """
    API endpoint to get specific employee details.
    
    Args:
        employee_id (int): ID of employee to retrieve
    
    Returns:
        JSON response with employee data or error
    """
    try:
        # Query employee by ID
        employee = Employee.query.get(employee_id)
        
        # Check if employee exist
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        
        # Return employee data
        return jsonify({
            'success': True,
            'data': employee.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Error fetching employee: {str(e)}'}), 500


@api_bp.route('/employee/<int:employee_id>/update', methods=['PUT'])
def update_employee(employee_id):
    """
    API endpoint to update existing employee information.
    
    Args:
        employee_id (int): ID of employee to update
    
    Expected JSON data:
        - Any employee field to update (name, email, phone, etc.)
    
    Returns:
        JSON response with updated employee data or error
    """
    try:
        # Query employee by ID
        employee = Employee.query.get(employee_id)
        
        # Check if employee exist
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        
        # Get JSON data
        data = request.json
        
        # Check email not duplicate (if updating email)
        if 'email' in data and data['email'] != employee.email:
            existing = Employee.query.filter_by(email=data['email']).first()
            if existing:
                return jsonify({'error': 'Email already exist'}), 400
        
        # Update fields if provided
        if 'name' in data:
            employee.name = data['name']
        if 'email' in data:
            employee.email = data['email']
        if 'phone' in data:
            employee.phone = data['phone']
        if 'address' in data:
            employee.address = data['address']
        if 'designation' in data:
            employee.designation = data['designation']
        if 'department' in data:
            employee.department = data['department']
        if 'salary' in data:
            employee.salary = float(data['salary'])
        if 'status' in data:
            employee.status = data['status']
        
        # Commit changes to database
        db.session.commit()
        
        # Return success response
        return jsonify({
            'success': True,
            'message': 'Employee updated successfully',
            'data': employee.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error updating employee: {str(e)}'}), 500


@api_bp.route('/employee/<int:employee_id>/delete', methods=['DELETE'])
def delete_employee(employee_id):
    """
    API endpoint to delete employee record.
    
    Args:
        employee_id (int): ID of employee to delete
    
    Returns:
        JSON response with success or error message
    """
    try:
        # Query employee by ID
        employee = Employee.query.get(employee_id)
        
        # Check if employee exist
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        
        # Delete employee from database
        db.session.delete(employee)
        db.session.commit()
        
        # Return success response
        return jsonify({
            'success': True,
            'message': 'Employee deleted successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error deleting employee: {str(e)}'}), 500


# ============================================================================
# API ENDPOINTS - ATTENDANCE TRACKING
# ============================================================================

@api_bp.route('/attendance/checkin', methods=['POST'])
def checkin_employee():
    """
    API endpoint to mark employee check-in (in-time) for attendance.
    
    Expected JSON data:
        - employee_id (int): ID of employee
        - attendance_date (str): Date of attendance (YYYY-MM-DD format)
    
    Returns:
        JSON response with attendance record or error message
    """
    try:
        # Get JSON data from request
        data = request.json
        
        # Validate required fields
        if 'employee_id' not in data or 'attendance_date' not in data:
            return jsonify({'error': 'Missing employee_id or attendance_date'}), 400
        
        employee_id = data['employee_id']
        
        # Check if employee exist
        employee = Employee.query.get(employee_id)
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        
        # Parse attendance date
        attendance_date = datetime.strptime(data['attendance_date'], '%Y-%m-%d').date()
        
        # Check if attendance record exist for this date
        attendance = Attendance.query.filter_by(
            employee_id=employee_id,
            attendance_date=attendance_date
        ).first()
        
        # If not exist, create new record
        if not attendance:
            attendance = Attendance(
                employee_id=employee_id,
                attendance_date=attendance_date,
                in_time=datetime.now(),
                status='present'
            )
            db.session.add(attendance)
        else:
            # If already exist, update in_time
            attendance.in_time = datetime.now()
            attendance.status = 'present'
        
        # Commit to database
        db.session.commit()
        
        # Return success response
        return jsonify({
            'success': True,
            'message': 'Check-in recorded successfully',
            'data': attendance.to_dict()
        }), 201
        
    except ValueError as ve:
        return jsonify({'error': f'Invalid date format: {str(ve)}'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error recording check-in: {str(e)}'}), 500


@api_bp.route('/attendance/checkout', methods=['POST'])
def checkout_employee():
    """
    API endpoint to mark employee check-out (out-time) for attendance.
    
    Expected JSON data:
        - employee_id (int): ID of employee
        - attendance_date (str): Date of attendance (YYYY-MM-DD format)
    
    Returns:
        JSON response with attendance record or error message
    """
    try:
        # Get JSON data from request
        data = request.json
        
        # Validate required fields
        if 'employee_id' not in data or 'attendance_date' not in data:
            return jsonify({'error': 'Missing employee_id or attendance_date'}), 400
        
        employee_id = data['employee_id']
        
        # Check if employee exist
        employee = Employee.query.get(employee_id)
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        
        # Parse attendance date
        attendance_date = datetime.strptime(data['attendance_date'], '%Y-%m-%d').date()
        
        # Get attendance record for this date
        attendance = Attendance.query.filter_by(
            employee_id=employee_id,
            attendance_date=attendance_date
        ).first()
        
        # Check if attendance record exist
        if not attendance:
            return jsonify({'error': 'No check-in record found for this date'}), 400
        
        # Update out_time
        attendance.out_time = datetime.now()
        
        # Commit to database
        db.session.commit()
        
        # Return success response
        return jsonify({
            'success': True,
            'message': 'Check-out recorded successfully',
            'data': attendance.to_dict()
        }), 200
        
    except ValueError as ve:
        return jsonify({'error': f'Invalid date format: {str(ve)}'}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Error recording check-out: {str(e)}'}), 500


@api_bp.route('/attendance/<int:employee_id>', methods=['GET'])
def get_attendance(employee_id):
    """
    API endpoint to retrieve attendance records for specific employee.
    
    Args:
        employee_id (int): ID of employee
    
    Query Parameters:
        - days (int): Number of days to retrieve (default: 30)
    
    Returns:
        JSON response with attendance records
    """
    try:
        # Check if employee exist
        employee = Employee.query.get(employee_id)
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        
        # Get number of days from query parameters (default: 30)
        days = request.args.get('days', 30, type=int)
        
        # Calculate date range
        start_date = datetime.now().date() - timedelta(days=days)
        
        # Query attendance records
        attendance_records = Attendance.query.filter(
            Attendance.employee_id == employee_id,
            Attendance.attendance_date >= start_date
        ).order_by(Attendance.attendance_date.desc()).all()
        
        # Convert to list of dictionaries
        records = [rec.to_dict() for rec in attendance_records]
        
        # Return success response
        return jsonify({
            'success': True,
            'total': len(records),
            'employee_id': employee_id,
            'data': records
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Error fetching attendance: {str(e)}'}), 500


@api_bp.route('/attendance/date/<attendance_date>', methods=['GET'])
def get_attendance_by_date(attendance_date):
    """
    API endpoint to retrieve attendance for all employees on specific date.
    
    Args:
        attendance_date (str): Date to query (YYYY-MM-DD format)
    
    Returns:
        JSON response with attendance records for the date
    """
    try:
        # Parse attendance date
        date_obj = datetime.strptime(attendance_date, '%Y-%m-%d').date()
        
        # Query all attendance for this date
        attendance_records = Attendance.query.filter_by(
            attendance_date=date_obj
        ).all()
        
        # Convert to list of dictionaries
        records = [rec.to_dict() for rec in attendance_records]
        
        # Return success response
        return jsonify({
            'success': True,
            'date': attendance_date,
            'total': len(records),
            'data': records
        }), 200
        
    except ValueError as ve:
        return jsonify({'error': f'Invalid date format: {str(ve)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Error fetching attendance: {str(e)}'}), 500


# ============================================================================
# API ENDPOINTS - REPORTING
# ============================================================================

@api_bp.route('/report/department-wise', methods=['GET'])
def report_department_wise():
    """
    API endpoint to get department-wise employee count report.
    
    Returns:
        JSON response with department statistics
    """
    try:
        # Query employees grouped by department
        department_data = db.session.query(
            Employee.department,
            db.func.count(Employee.id).label('employee_count')
        ).group_by(Employee.department).all()
        
        # Convert to list of dictionaries
        report_data = [
            {'department': dept[0], 'employee_count': dept[1]}
            for dept in department_data
        ]
        
        # Return success response
        return jsonify({
            'success': True,
            'total_departments': len(report_data),
            'total_employees': sum([item['employee_count'] for item in report_data]),
            'data': report_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Error generating report: {str(e)}'}), 500


@api_bp.route('/report/attendance-summary', methods=['GET'])
def report_attendance_summary():
    """
    API endpoint to get attendance summary report.
    
    Returns:
        JSON response with attendance statistics
    """
    try:
        # Get today date
        today = datetime.now().date()
        
        # Query attendance for today
        present_today = Attendance.query.filter(
            Attendance.attendance_date == today,
            Attendance.status == 'present'
        ).count()
        
        # Query absent employees today
        absent_today = Employee.query.count() - present_today
        
        # Return success response
        return jsonify({
            'success': True,
            'date': today.strftime('%Y-%m-%d'),
            'present': present_today,
            'absent': absent_today,
            'total_employees': Employee.query.count()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Error generating report: {str(e)}'}), 500
