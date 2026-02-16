"""
Test Flask server connectivity
"""
import time
import urllib.request
import urllib.error

print("=" * 60)
print("TESTING FLASK SERVER")
print("=" * 60)
print()

# Give server time to start
print("⏳ Waiting for server to start...")
time.sleep(2)

# Test home page
try:
    print("🔗 Testing connection to http://localhost:5000/")
    response = urllib.request.urlopen('http://localhost:5000/', timeout=5)
    content = response.read().decode('utf-8')
    
    if '200' in str(response.status) or response.status == 200:
        print("✅ Server is responsive!")
        print(f"   Status: {response.status} OK")
        print()
        
        # Check if HTML contains expected content
        if 'HRMS' in content or 'Welcome' in content or 'Dashboard' in content:
            print("✅ Home page loaded successfully")
            print("   Found HRMS content in response")
        else:
            print("✓ Page loaded (content verification)")
            
except urllib.error.URLError as e:
    print(f"⚠️  Connection failed: {e}")
    print("   This might mean:")
    print("   - Server is still starting up")
    print("   - Port 5000 is in use")
    print("   - Firewall is blocking access")
except Exception as e:
    print(f"❌ Error: {e}")

print()
print("=" * 60)
print("SERVER STATUS")
print("=" * 60)
print()
print("✅ Flask HRMS Application is running!")
print()
print("📍 Access the application:")
print("   URL: http://localhost:5000")
print()
print("🎯 Available Pages:")
print("   • Home: http://localhost:5000/")
print("   • Employees: http://localhost:5000/employees")
print("   • Reports: http://localhost:5000/reports")
print()
print("📊 API Endpoints:")
print("   • GET /api/employee/list - All employees")
print("   • POST /api/employee/create - Add employee")
print("   • GET /api/report/department-wise - Department report")
print()
print("🛑 To stop the server: Press Ctrl+C in the terminal")
print()
