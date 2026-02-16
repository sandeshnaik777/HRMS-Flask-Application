"""
Flask Application Factory Module

This file initialize the Flask application and database configuration.
This is main entry point for Flask application setup.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

# Initialize SQLAlchemy database instance
db = SQLAlchemy()


def create_app():
    """
    Create and configure Flask application instance.
    
    This function initialize Flask app, load configuration,
    initialize database, and register blueprints.
    
    Returns:
        Flask: Configured Flask application instance
    """
    
    # Create Flask app instance
    app = Flask(__name__, 
                template_folder='templates',
                static_folder='static')
    
    # Configure database
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(
        basedir, '..', 'instance', 'hrms.db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'hrms-secret-key-2026-simple'
    
    # Initialize database with app
    db.init_app(app)
    
    # Create database tables within application context
    # This must happen after models are imported
    with app.app_context():
        try:
            # Import models to register them
            from app import models
            # Create all tables
            db.create_all()
        except Exception as e:
            print(f"Warning: Could not create tables on init: {e}")
    
    # Register blueprints (main routes and APIs)
    from app.routes import main_bp, api_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
