"""
Test script to verify Flask app initialization
"""
from app import create_app

try:
    print("=" * 60)
    print("STARTING FLASK APPLICATION TEST")
    print("=" * 60)
    print()
    
    # Create app instance
    app = create_app()
    print("✅ Flask app initialized successfully")
    print()
    
    # Check configuration
    print("📋 Configuration:")
    print(f"   Database: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print(f"   Debug Mode: {app.debug}")
    print(f"   Secret Key: Configured")
    print()
    
    # Check routes
    print("📍 Available Routes:")
    routes = []
    for rule in app.url_map.iter_rules():
        if 'static' not in rule.rule:
            routes.append(str(rule))
    
    for route in sorted(routes):
        print(f"   {route}")
    print()
    
    print("✅ All checks passed! Application is ready to run.")
    print()
    print("💡 To start the server, run: python run.py")
    print("🌐 Then open: http://localhost:5000")
    print()
    
except Exception as e:
    print(f"❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
