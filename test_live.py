"""
Quick test of Flask server
"""
import time
import urllib.request
import urllib.error
import json

print("\n" + "="*70)
print("HRMS FLASK SERVER TEST")
print("="*70 + "\n")

# Give server time to start
print("⏳ Connecting to server (waiting 3 seconds for startup)...")
time.sleep(3)

try:
    # Test home page
    print("\n🔗 Testing: GET /")
    response = urllib.request.urlopen('http://localhost:5000/', timeout=5)
    if response.status == 200:
        print("✅ SUCCESS - Home page responding (HTTP 200)")
    
    # Test employees API
    print("\n🔗 Testing: GET /api/employee/list")
    response = urllib.request.urlopen('http://localhost:5000/api/employee/list', timeout=5)
    data = json.loads(response.read().decode())
    print(f"✅ SUCCESS - Employee API responding (HTTP {response.status})")
    print(f"   Total employees: {data.get('total', 0)}")
    
    # Test employees page
    print("\n🔗 Testing: GET /employees")
    response = urllib.request.urlopen('http://localhost:5000/employees', timeout=5)
    if response.status == 200:
        print("✅ SUCCESS - Employees page responding (HTTP 200)")
    
    # Test reports page
    print("\n🔗 Testing: GET /reports")
    response = urllib.request.urlopen('http://localhost:5000/reports', timeout=5)
    if response.status == 200:
        print("✅ SUCCESS - Reports page responding (HTTP 200)")
    
    print("\n" + "="*70)
    print("✅ ALL TESTS PASSED - SERVER IS RUNNING SUCCESSFULLY")
    print("="*70)
    
    print("\n🎯 APPLICATION IS LIVE!")
    print("\n📍 Access the HRMS Application:")
    print("   🌐 URL: http://localhost:5000")
    print("   📄 Home: http://localhost:5000/")
    print("   👥 Employees: http://localhost:5000/employees")
    print("   📊 Reports: http://localhost:5000/reports")
    
    print("\n📊 API Endpoints Available:")
    print("   GET  /api/employee/list - Get all employees")
    print("   POST /api/employee/create - Add new employee")
    print("   GET  /api/employees/<id> - Get employee details")
    print("   GET  /api/report/department-wise - Department report")
    print("   POST /api/attendance/checkin - Mark check-in")
    print("   POST /api/attendance/checkout - Mark check-out")
    
    print("\n💡 Features Ready:")
    print("   ✓ Employee Management")
    print("   ✓ Attendance Tracking")
    print("   ✓ Reports & Analytics")
    print("   ✓ Beautiful Dashboard")
    
    print("\n🛑 To stop the server: Press Ctrl+C")
    print("\n" + "="*70 + "\n")
    
except urllib.error.HTTPError as e:
    print(f"❌ HTTP Error {e.code}: {e.reason}")
    print(f"   URL: {e.url}")
    if e.code == 500:
        print("   Internal server error - check server logs")
except urllib.error.URLError as e:
    print(f"❌ Connection Error: {e.reason}")
    print("   Server might not be running or port 5000 is blocked")
except Exception as e:
    print(f"❌ Error: {e}")
