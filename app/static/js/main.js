/**
 * HRMS Flask Application - Main JavaScript File
 * 
 * This file contain all JavaScript functionality for HRMS application.
 * Include form handling, API calls, and UI interactions.
 */

// ============================================================================
// API HELPER FUNCTIONS
// ============================================================================

/**
 * Make API request to backend.
 * 
 * This function handle all API requests with proper error handling.
 * Support GET, POST, PUT, DELETE methods.
 * 
 * @param {string} endpoint - API endpoint URL
 * @param {string} method - HTTP method (GET, POST, PUT, DELETE)
 * @param {object} data - Data to send in request body (for POST/PUT)
 * @returns {Promise} - Promise with API response
 */
async function apiRequest(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json'
            }
        };

        if (data && (method === 'POST' || method === 'PUT')) {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(endpoint, options);
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || 'API request failed');
        }

        return result;
    } catch (error) {
        console.error('API Error:', error);
        showAlert('Error: ' + error.message, 'error');
        throw error;
    }
}

// ============================================================================
// UI HELPER FUNCTIONS
// ============================================================================

/**
 * Display alert message to user.
 * 
 * Show success, error, or warning messages at top of page.
 * 
 * @param {string} message - Message to display
 * @param {string} type - Message type (success, error, warning)
 */
function showAlert(message, type = 'success') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;

    // Add to page
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
    } else {
        document.body.insertBefore(alertDiv, document.body.firstChild);
    }

    // Auto-remove after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

/**
 * Format date string to readable format.
 * 
 * Convert YYYY-MM-DD to readable date format.
 * 
 * @param {string} dateString - Date in YYYY-MM-DD format
 * @returns {string} - Formatted date string
 */
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    const date = new Date(dateString + 'T00:00:00');
    return date.toLocaleDateString('en-US', options);
}

/**
 * Format time string to readable format.
 * 
 * Convert HH:MM:SS to readable time format.
 * 
 * @param {string} timeString - Time in HH:MM:SS format
 * @returns {string} - Formatted time string
 */
function formatTime(timeString) {
    if (!timeString) return 'N/A';
    return timeString.substring(0, 5); // Return HH:MM format
}

/**
 * Get initials from name.
 * 
 * Extract first letters of first and last name.
 * 
 * @param {string} name - Full name
 * @returns {string} - Initials (2 characters)
 */
function getInitials(name) {
    const parts = name.split(' ');
    return parts.map(part => part[0]).join('').toUpperCase().substring(0, 2);
}

// ============================================================================
// EMPLOYEE MANAGEMENT FUNCTIONS
// ============================================================================

/**
 * Create new employee via API.
 * 
 * Send employee data to backend and create new record.
 * 
 * @param {object} employeeData - Employee information
 */
async function createEmployee(employeeData) {
    try {
        const response = await apiRequest('/api/employee/create', 'POST', employeeData);
        showAlert('Employee created successfully!', 'success');
        
        // Redirect to employee list after 1 second
        setTimeout(() => {
            window.location.href = '/employees';
        }, 1000);
    } catch (error) {
        console.error('Error creating employee:', error);
    }
}

/**
 * Delete employee via API.
 * 
 * Confirm deletion then send delete request to backend.
 * 
 * @param {number} employeeId - ID of employee to delete
 */
async function deleteEmployee(employeeId) {
    if (!confirm('Are you sure you want to delete this employee?')) {
        return;
    }

    try {
        await apiRequest(`/api/employee/${employeeId}/delete`, 'DELETE');
        showAlert('Employee deleted successfully!', 'success');
        
        // Reload page after 1 second
        setTimeout(() => {
            window.location.reload();
        }, 1000);
    } catch (error) {
        console.error('Error deleting employee:', error);
    }
}

/**
 * Update employee information via API.
 * 
 * Send updated employee data to backend.
 * 
 * @param {number} employeeId - ID of employee to update
 * @param {object} updateData - Fields to update
 */
async function updateEmployee(employeeId, updateData) {
    try {
        const response = await apiRequest(`/api/employee/${employeeId}/update`, 'PUT', updateData);
        showAlert('Employee updated successfully!', 'success');
        
        // Reload page after 1 second
        setTimeout(() => {
            window.location.reload();
        }, 1000);
    } catch (error) {
        console.error('Error updating employee:', error);
    }
}

// ============================================================================
// ATTENDANCE FUNCTIONS
// ============================================================================

/**
 * Mark employee check-in (in-time) for attendance.
 * 
 * Record employee arrival time for today.
 * 
 * @param {number} employeeId - ID of employee
 * @param {string} date - Date in YYYY-MM-DD format
 */
async function markCheckIn(employeeId, date) {
    try {
        const data = {
            employee_id: employeeId,
            attendance_date: date
        };

        const response = await apiRequest('/api/attendance/checkin', 'POST', data);
        showAlert('Check-in recorded successfully! Time: ' + formatTime(response.data.in_time), 'success');

        // Reload attendance list
        setTimeout(() => {
            window.location.reload();
        }, 1000);
    } catch (error) {
        console.error('Error marking check-in:', error);
    }
}

/**
 * Mark employee check-out (out-time) for attendance.
 * 
 * Record employee departure time for today.
 * 
 * @param {number} employeeId - ID of employee
 * @param {string} date - Date in YYYY-MM-DD format
 */
async function markCheckOut(employeeId, date) {
    try {
        const data = {
            employee_id: employeeId,
            attendance_date: date
        };

        const response = await apiRequest('/api/attendance/checkout', 'POST', data);
        showAlert('Check-out recorded successfully! Time: ' + formatTime(response.data.out_time), 'success');

        // Reload attendance list
        setTimeout(() => {
            window.location.reload();
        }, 1000);
    } catch (error) {
        console.error('Error marking check-out:', error);
    }
}

// ============================================================================
// FORM HANDLING
// ============================================================================

/**
 * Handle employee form submission.
 * 
 * Get form data and send to API to create new employee.
 * Validate phone number before submission.
 * 
 * @param {Event} event - Form submission event
 */
function handleEmployeeForm(event) {
    event.preventDefault();

    // Get form element
    const form = event.target;

    // Get phone value and validate
    const phoneValue = form.querySelector('[name="phone"]').value.trim();
    
    // Check if phone is empty
    if (!phoneValue) {
        showAlert('❌ Phone number is required', 'error');
        return;
    }
    
    // Validate phone number: must be digits only
    if (!/^\d+$/.test(phoneValue)) {
        showAlert('❌ Phone number must contain only digits (0-9). No letters or special characters allowed', 'error');
        return;
    }
    
    // Validate phone length
    if (phoneValue.length < 7 || phoneValue.length > 15) {
        showAlert('❌ Phone number must be between 7 and 15 digits', 'error');
        return;
    }

    // Get form data
    const formData = {
        name: form.querySelector('[name="name"]').value.trim(),
        email: form.querySelector('[name="email"]').value.trim(),
        phone: phoneValue,
        address: form.querySelector('[name="address"]').value.trim(),
        designation: form.querySelector('[name="designation"]').value.trim(),
        department: form.querySelector('[name="department"]').value.trim(),
        salary: form.querySelector('[name="salary"]').value.trim(),
        date_of_joining: form.querySelector('[name="date_of_joining"]').value
    };

    // Validate name is not empty
    if (!formData.name) {
        showAlert('❌ Employee name is required', 'error');
        return;
    }

    // Validate email format
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(formData.email)) {
        showAlert('❌ Please enter a valid email address', 'error');
        return;
    }

    // Validate salary is positive
    const salary = parseFloat(formData.salary);
    if (isNaN(salary) || salary <= 0) {
        showAlert('❌ Salary must be a positive number', 'error');
        return;
    }

    // Create employee
    createEmployee(formData);
}

/**
 * Handle attendance form submission.
 * 
 * Get form data and mark attendance.
 * 
 * @param {Event} event - Form submission event
 */
function handleAttendanceForm(event) {
    event.preventDefault();

    const form = event.target;
    const employeeId = parseInt(form.querySelector('[name="employee_id"]').value);
    const date = form.querySelector('[name="date"]').value;
    const action = form.querySelector('[name="action"]').value;

    if (action === 'checkin') {
        markCheckIn(employeeId, date);
    } else if (action === 'checkout') {
        markCheckOut(employeeId, date);
    }
}

// ============================================================================
// PAGE INITIALIZATION
// ============================================================================

/**
 * Initialize page when DOM is loaded.
 * 
 * Set up event listeners and initialize UI components.
 */
document.addEventListener('DOMContentLoaded', function () {
    // Get current date in YYYY-MM-DD format
    const today = new Date().toISOString().split('T')[0];

    // Set today date in date inputs
    const dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(input => {
        if (!input.value) {
            input.value = today;
        }
    });

    // Add event listeners for forms
    const employeeForm = document.getElementById('employeeForm');
    if (employeeForm) {
        employeeForm.addEventListener('submit', handleEmployeeForm);
    }

    const attendanceForm = document.getElementById('attendanceForm');
    if (attendanceForm) {
        attendanceForm.addEventListener('submit', handleAttendanceForm);
    }

    // Initialize charts if Chart.js is available
    if (typeof Chart !== 'undefined') {
        initializeCharts();
    }
});

/**
 * Initialize charts on reports page.
 * 
 * Create Chart.js charts for department and attendance statistics.
 */
function initializeCharts() {
    // Get department chart if exist on page
    const deptChartCanvas = document.getElementById('departmentChart');
    if (deptChartCanvas) {
        // Get data from data attributes
        const depts = JSON.parse(deptChartCanvas.getAttribute('data-departments'));
        const counts = JSON.parse(deptChartCanvas.getAttribute('data-counts'));

        // Create bar chart
        new Chart(deptChartCanvas, {
            type: 'bar',
            data: {
                labels: depts,
                datasets: [{
                    label: 'Number of Employees',
                    data: counts,
                    backgroundColor: [
                        '#3498db',
                        '#2ecc71',
                        '#f39c12',
                        '#e74c3c',
                        '#9b59b6',
                        '#1abc9c'
                    ],
                    borderRadius: 5
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    // Get pie chart if exist on page
    const pieChartCanvas = document.getElementById('departmentPieChart');
    if (pieChartCanvas) {
        // Get data from data attributes
        const depts = JSON.parse(pieChartCanvas.getAttribute('data-departments'));
        const counts = JSON.parse(pieChartCanvas.getAttribute('data-counts'));

        // Create pie chart
        new Chart(pieChartCanvas, {
            type: 'pie',
            data: {
                labels: depts,
                datasets: [{
                    data: counts,
                    backgroundColor: [
                        '#3498db',
                        '#2ecc71',
                        '#f39c12',
                        '#e74c3c',
                        '#9b59b6',
                        '#1abc9c'
                    ]
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'right'
                    }
                }
            }
        });
    }
}

// ============================================================================
// MODAL FUNCTIONS
// ============================================================================

/**
 * Open modal dialog.
 * 
 * Display modal with specified ID.
 * 
 * @param {string} modalId - ID of modal element
 */
function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'block';
    }
}

/**
 * Close modal dialog.
 * 
 * Hide modal with specified ID.
 * 
 * @param {string} modalId - ID of modal element
 */
function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.display = 'none';
    }
}

// Initialize modal close buttons
document.addEventListener('DOMContentLoaded', function () {
    // Close modal when X button clicked
    const closeButtons = document.querySelectorAll('.modal-close');
    closeButtons.forEach(btn => {
        btn.addEventListener('click', function (e) {
            const modal = e.target.closest('.modal');
            if (modal) {
                modal.style.display = 'none';
            }
        });
    });

    // Close modal when clicking outside modal-content
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        modal.addEventListener('click', function (e) {
            if (e.target === modal) {
                modal.style.display = 'none';
            }
        });
    });
});
