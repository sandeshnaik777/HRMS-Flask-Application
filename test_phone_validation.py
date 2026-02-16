"""
Test phone number validation
"""
import urllib.request
import urllib.error
import json
import time

print("\n" + "="*70)
print("PHONE NUMBER VALIDATION TEST")
print("="*70 + "\n")

time.sleep(2)

# Test cases
test_cases = [
    # Valid phone numbers
    {
        "name": "Valid 10-digit phone",
        "phone": "9876543210",
        "should_pass": True
    },
    {
        "name": "Valid 7-digit phone",
        "phone": "1234567",
        "should_pass": True
    },
    {
        "name": "Valid 15-digit phone",
        "phone": "123456789012345",
        "should_pass": True
    },
    # Invalid phone numbers
    {
        "name": "Phone with letters",
        "phone": "12345abc67",
        "should_pass": False
    },
    {
        "name": "Phone with special characters",
        "phone": "123-456-7890",
        "should_pass": False
    },
    {
        "name": "Phone with spaces",
        "phone": "123 456 7890",
        "should_pass": False
    },
    {
        "name": "Too short (6 digits)",
        "phone": "123456",
        "should_pass": False
    },
    {
        "name": "Too long (16 digits)",
        "phone": "1234567890123456",
        "should_pass": False
    },
    {
        "name": "Phone with plus sign",
        "phone": "+919876543210",
        "should_pass": False
    },
]

results = []

for test in test_cases:
    try:
        employee_data = {
            "name": "Test Employee",
            "email": f"test_{test['phone']}@example.com",
            "phone": test['phone'],
            "address": "123 Test Street",
            "designation": "Test Role",
            "department": "Testing",
            "salary": 50000,
            "date_of_joining": "2026-01-15"
        }
        
        req = urllib.request.Request(
            'http://localhost:5000/api/employee/create',
            data=json.dumps(employee_data).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        
        try:
            with urllib.request.urlopen(req, timeout=5) as response:
                result = json.loads(response.read().decode())
                if test['should_pass']:
                    print(f"✅ PASS: {test['name']}")
                    print(f"   Phone: {test['phone']}")
                    print(f"   Result: Successfully created employee\n")
                    results.append(("✅", test['name']))
                else:
                    print(f"❌ FAIL: {test['name']}")
                    print(f"   Phone: {test['phone']}")
                    print(f"   Expected: Rejection, Got: Acceptance")
                    print(f"   Result: {result}\n")
                    results.append(("❌", test['name']))
        
        except urllib.error.HTTPError as e:
            error_msg = json.loads(e.read().decode())
            if not test['should_pass']:
                print(f"✅ PASS: {test['name']}")
                print(f"   Phone: {test['phone']}")
                print(f"   Error: {error_msg['error']}\n")
                results.append(("✅", test['name']))
            else:
                print(f"❌ FAIL: {test['name']}")
                print(f"   Phone: {test['phone']}")
                print(f"   Expected: Acceptance, Got: Rejection")
                print(f"   Error: {error_msg['error']}\n")
                results.append(("❌", test['name']))
    
    except Exception as e:
        print(f"❌ ERROR: {test['name']}")
        print(f"   Phone: {test['phone']}")
        print(f"   Exception: {e}\n")
        results.append(("❌", test['name']))

print("="*70)
print("VALIDATION TEST SUMMARY")
print("="*70 + "\n")

passed = sum(1 for r in results if r[0] == "✅")
total = len(results)

for status, name in results:
    print(f"{status} {name}")

print(f"\nTotal: {passed}/{total} tests passed\n")

if passed == total:
    print("✅ ALL PHONE VALIDATION TESTS PASSED!")
else:
    print(f"⚠️  {total - passed} test(s) failed")

print("\n" + "="*70 + "\n")
