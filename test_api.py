#!/usr/bin/env python3
"""
Test script for Employee Management System API
This script demonstrates all CRUD operations using the REST API
"""

import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000/api"

def test_api():
    print("🚀 Testing Employee Management System API")
    print("=" * 50)
    
    # Test 1: Get all employees (should be empty initially)
    print("\n1. Testing GET /api/employees (initial state)")
    response = requests.get(f"{BASE_URL}/employees")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 2: Create first employee
    print("\n2. Testing POST /api/employees (create employee)")
    new_employee = {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "role": "Developer",
        "salary": 75000
    }
    response = requests.post(f"{BASE_URL}/employees", json=new_employee)
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    if data.get('success'):
        employee_id = data['employee']['id']
        print(f"✅ Employee created with ID: {employee_id}")
    else:
        print("❌ Failed to create employee")
        return
    
    # Test 3: Create second employee
    print("\n3. Testing POST /api/employees (create another employee)")
    new_employee2 = {
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "role": "Manager",
        "salary": 85000
    }
    response = requests.post(f"{BASE_URL}/employees", json=new_employee2)
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    if data.get('success'):
        employee_id2 = data['employee']['id']
        print(f"✅ Employee created with ID: {employee_id2}")
    
    # Test 4: Get all employees (should now have 2)
    print("\n4. Testing GET /api/employees (after adding employees)")
    response = requests.get(f"{BASE_URL}/employees")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 5: Get specific employee
    print(f"\n5. Testing GET /api/employees/{employee_id}")
    response = requests.get(f"{BASE_URL}/employees/{employee_id}")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 6: Update employee
    print(f"\n6. Testing PUT /api/employees/{employee_id}")
    update_data = {
        "salary": 80000,
        "role": "Senior Developer"
    }
    response = requests.put(f"{BASE_URL}/employees/{employee_id}", json=update_data)
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 7: Test validation error (duplicate email)
    print("\n7. Testing validation (duplicate email)")
    duplicate_employee = {
        "name": "Test User",
        "email": "john.doe@example.com",  # This email already exists
        "role": "Tester",
        "salary": 60000
    }
    response = requests.post(f"{BASE_URL}/employees", json=duplicate_employee)
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 8: Test validation error (missing fields)
    print("\n8. Testing validation (missing required fields)")
    invalid_employee = {
        "name": "Incomplete User"
        # Missing email, role, salary
    }
    response = requests.post(f"{BASE_URL}/employees", json=invalid_employee)
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 9: Test 404 error
    print("\n9. Testing GET /api/employees/999 (non-existent employee)")
    response = requests.get(f"{BASE_URL}/employees/999")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 10: Delete employee
    print(f"\n10. Testing DELETE /api/employees/{employee_id}")
    response = requests.delete(f"{BASE_URL}/employees/{employee_id}")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    # Test 11: Verify deletion
    print("\n11. Testing GET /api/employees (after deletion)")
    response = requests.get(f"{BASE_URL}/employees")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Response: {json.dumps(data, indent=2)}")
    
    print("\n" + "=" * 50)
    print("🎉 API testing completed!")
    print("\n💡 You can also test the web interface at: http://127.0.0.1:5000")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("❌ Error: Could not connect to the Flask application.")
        print("Make sure the Flask app is running on http://127.0.0.1:5000")
        print("Run: python app.py")
    except Exception as e:
        print(f"❌ Error: {e}")
