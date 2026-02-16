"""
HRMS Flask Application - Main Entry Point

This is the main file to run the Flask application.
Execute this file to start the HRMS system.

Usage:
    python run.py

The application will run on http://localhost:5000
"""

from app import create_app

# Create Flask application instance
app = create_app()

# Configuration for development
if __name__ == '__main__':
    """
    Run Flask development server.
    
    - debug=True: Enable debug mode (auto-reload on file changes)
    - host='0.0.0.0': Allow access from any IP address
    - port=5000: Run on port 5000 (default Flask port)
    """
    app.run(debug=True, host='0.0.0.0', port=5000)
