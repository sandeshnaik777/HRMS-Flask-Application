#!/usr/bin/env python3
"""
Test phone number validation after fix
"""

import requests
import time

# Wait for server to be ready
time.sleep(1)

print('🧪 PHONE VALIDATION TESTING (AFTER FIX)')
print('=' * 60)

test_cases = [
    {
        'name': 'Valid 10-digit phone',
        'phone': '1234567890',
        'should_pass': True
    },
    {
        'name': 'Valid 7-digit phone',
        'phone': '1234567',
        'should_pass': True
    },
    {
        'name': 'Valid 15-digit phone',
        'phone': '123456789012345',
        'should_pass': True
    },
    {
        'name': 'Invalid - phone with letters',
        'phone': '12345abc67',
        'should_pass': False
    },
    {
        'name': 'Invalid - phone with dashes',
        'phone': '123-456-7890',
        'should_pass': False
    },
    {
        'name': 'Invalid - phone with spaces',
        'phone': '123 456 7890',
        'should_pass': False
    },
    {
        'name': 'Invalid - too short (6 digits)',
        'phone': '123456',
        'should_pass': False
    },
    {
        'name': 'Invalid - too long (16 digits)',
        'phone': '1234567890123456',
        'should_pass': False
    },
    {
        'name': 'Invalid - with plus sign',
        'phone': '+1234567890',
        'should_pass': False
    },
]

passed = 0
failed = 0
counter = 1

for test in test_cases:
    test_data = {
        'name': f'Test User {counter}',
        'email': f'test{counter}@example.com',
        'phone': test['phone'],
        'address': '123 Main Street',
        'designation': 'Developer',
        'department': 'IT',
        'salary': '50000',
        'date_of_joining': '2024-01-15'
    }
    
    try:
        response = requests.post('http://localhost:5000/api/employee/create', 
                               json=test_data, timeout=5)
        success = response.status_code == 201
        
        if success == test['should_pass']:
            status = '✅ PASSED'
            passed += 1
        else:
            status = '❌ FAILED'
            failed += 1
        
        expected = 'Accept' if test['should_pass'] else 'Reject'
        actual = 'Accept' if success else 'Reject'
        
        print(f'{status} - {test["name"]}')
        print(f'       Phone: {test["phone"]}')
        print(f'       Expected: {expected}, Got: {actual}')
        
        if success != test['should_pass']:
            print(f'       Response: {response.json()}')
        print()
        
    except Exception as e:
        print(f'❌ ERROR - {test["name"]}')
        print(f'       Phone: {test["phone"]}')
        print(f'       Error: {str(e)}')
        print()
        failed += 1
    
    counter += 1

print('=' * 60)
print(f'RESULTS: {passed}/{len(test_cases)} PASSED ✅')
if failed > 0:
    print(f'         {failed}/{len(test_cases)} FAILED ❌')
else:
    print('All tests passed! 🎉')
