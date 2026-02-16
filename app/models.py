"""
Database Models Module

This file contain all database model definitions for HRMS system.
Models include Employee and Attendance tracking models.
"""

from app import db
from datetime import datetime


class Employee(db.Model):
    """
    Employee Model - Store employee information in database.
    
    Attributes:
        id (int): Unique employee identifier
        name (str): Full name of employee
        email (str): Email address (unique)
        phone (str): Phone number
        address (str): Residential address
        designation (str): Job title/position
        department (str): Department name
        date_of_joining (datetime): Joining date
        salary (float): Monthly salary
        status (str): Employee status (active/inactive)
        created_at (datetime): Record creation timestamp
    """
    
    # Define table name in database
    __tablename__ = 'employee'
    
    # Column definitions
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(15), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    designation = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    date_of_joining = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    salary = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='active', nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship with Attendance model
    attendance_records = db.relationship('Attendance', backref='employee', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        """String representation of Employee object"""
        return f'<Employee {self.id} - {self.name}>'
    
    def to_dict(self):
        """
        Convert Employee object to dictionary.
        
        Returns:
            dict: Employee data as dictionary for JSON responses
        """
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'designation': self.designation,
            'department': self.department,
            'date_of_joining': self.date_of_joining.strftime('%Y-%m-%d'),
            'salary': self.salary,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Attendance(db.Model):
    """
    Attendance Model - Track employee attendance with in-time and out-time.
    
    Attributes:
        id (int): Unique attendance record identifier
        employee_id (int): Foreign key reference to Employee
        attendance_date (datetime): Date of attendance
        in_time (datetime): Check-in time
        out_time (datetime): Check-out time
        status (str): Attendance status (present/absent/half-day/leave)
        created_at (datetime): Record creation timestamp
    """
    
    # Define table name in database
    __tablename__ = 'attendance'
    
    # Column definitions
    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)
    attendance_date = db.Column(db.Date, nullable=False)
    in_time = db.Column(db.DateTime, nullable=True)
    out_time = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(20), default='absent', nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        """String representation of Attendance object"""
        return f'<Attendance {self.id} - Employee {self.employee_id}>'
    
    def to_dict(self):
        """
        Convert Attendance object to dictionary.
        
        Returns:
            dict: Attendance data as dictionary for JSON responses
        """
        return {
            'id': self.id,
            'employee_id': self.employee_id,
            'attendance_date': self.attendance_date.strftime('%Y-%m-%d'),
            'in_time': self.in_time.strftime('%H:%M:%S') if self.in_time else None,
            'out_time': self.out_time.strftime('%H:%M:%S') if self.out_time else None,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
