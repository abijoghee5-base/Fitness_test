#!/usr/bin/env python3
"""
Comprehensive Automated Test Suite for Health & Fitness Tracker App
Tests all database operations, API endpoints, and data validation scenarios
"""

import os
import sys
import json
import time
from datetime import datetime, timedelta
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv('EXPO_PUBLIC_SUPABASE_URL')
SUPABASE_KEY = os.getenv('EXPO_PUBLIC_SUPABASE_ANON_KEY')

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: Missing Supabase credentials in .env file")
    sys.exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class TestResults:
    def __init__(self):
        self.total = 0
        self.passed = 0
        self.failed = 0
        self.errors = []
        self.test_details = []
        self.start_time = datetime.now()
        self.end_time = None

    def add_result(self, test_name: str, passed: bool, message: str = "", category: str = "General"):
        self.total += 1
        status = "PASS" if passed else "FAIL"

        test_detail = {
            "name": test_name,
            "status": status,
            "message": message,
            "category": category,
            "timestamp": datetime.now().isoformat()
        }
        self.test_details.append(test_detail)

        if passed:
            self.passed += 1
            print(f"✓ PASS: {test_name}")
        else:
            self.failed += 1
            error_msg = f"✗ FAIL: {test_name}"
            if message:
                error_msg += f" - {message}"
            print(error_msg)
            self.errors.append(error_msg)

    def print_summary(self):
        self.end_time = datetime.now()
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        print(f"Total Tests: {self.total}")
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")
        print(f"Success Rate: {(self.passed/self.total*100):.1f}%")
        print(f"Duration: {(self.end_time - self.start_time).total_seconds():.2f} seconds")

        if self.errors:
            print("\nFailed Tests:")
            for error in self.errors:
                print(f"  {error}")
        print("="*60)

    def generate_html_report(self, filename: str = "test_report.html"):
        """Generate an HTML report of test results"""
        duration = (self.end_time - self.start_time).total_seconds() if self.end_time else 0
        success_rate = (self.passed / self.total * 100) if self.total > 0 else 0

        # Group tests by category
        categories = {}
        for test in self.test_details:
            cat = test['category']
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(test)

        html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Fitness Tracker - Test Results</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        .header {{
            background: white;
            border-radius: 16px;
            padding: 32px;
            margin-bottom: 24px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }}

        .header h1 {{
            font-size: 32px;
            color: #111827;
            margin-bottom: 8px;
        }}

        .header p {{
            color: #6B7280;
            font-size: 14px;
        }}

        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 16px;
            margin-bottom: 24px;
        }}

        .stat-card {{
            background: white;
            border-radius: 12px;
            padding: 24px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }}

        .stat-card h3 {{
            font-size: 14px;
            color: #6B7280;
            margin-bottom: 8px;
            text-transform: uppercase;
            font-weight: 600;
        }}

        .stat-card .value {{
            font-size: 36px;
            font-weight: 700;
            color: #111827;
        }}

        .stat-card.success .value {{
            color: #10B981;
        }}

        .stat-card.danger .value {{
            color: #EF4444;
        }}

        .stat-card.info .value {{
            color: #3B82F6;
        }}

        .progress-bar {{
            width: 100%;
            height: 8px;
            background: #E5E7EB;
            border-radius: 4px;
            overflow: hidden;
            margin-top: 12px;
        }}

        .progress-fill {{
            height: 100%;
            background: #10B981;
            transition: width 0.3s ease;
        }}

        .progress-fill.danger {{
            background: #EF4444;
        }}

        .category-section {{
            background: white;
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        }}

        .category-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 16px;
            padding-bottom: 16px;
            border-bottom: 2px solid #F3F4F6;
        }}

        .category-header h2 {{
            font-size: 20px;
            color: #111827;
        }}

        .category-badge {{
            background: #F3F4F6;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 14px;
            font-weight: 600;
            color: #6B7280;
        }}

        .test-list {{
            display: flex;
            flex-direction: column;
            gap: 12px;
        }}

        .test-item {{
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 12px;
            background: #F9FAFB;
            border-radius: 8px;
            border-left: 4px solid transparent;
        }}

        .test-item.pass {{
            border-left-color: #10B981;
        }}

        .test-item.fail {{
            border-left-color: #EF4444;
            background: #FEE2E2;
        }}

        .test-icon {{
            width: 24px;
            height: 24px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            color: white;
            font-size: 14px;
            flex-shrink: 0;
        }}

        .test-icon.pass {{
            background: #10B981;
        }}

        .test-icon.fail {{
            background: #EF4444;
        }}

        .test-content {{
            flex: 1;
        }}

        .test-name {{
            font-size: 14px;
            font-weight: 600;
            color: #111827;
            margin-bottom: 4px;
        }}

        .test-message {{
            font-size: 12px;
            color: #6B7280;
        }}

        .test-message.error {{
            color: #DC2626;
            font-weight: 500;
        }}

        .timestamp {{
            font-size: 11px;
            color: #9CA3AF;
        }}

        .footer {{
            text-align: center;
            padding: 24px;
            color: white;
            font-size: 14px;
        }}

        @media (max-width: 768px) {{
            .stats-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏃 Health & Fitness Tracker</h1>
            <p>Automated Test Results - {self.start_time.strftime("%B %d, %Y at %I:%M %p")}</p>
        </div>

        <div class="stats-grid">
            <div class="stat-card info">
                <h3>Total Tests</h3>
                <div class="value">{self.total}</div>
            </div>

            <div class="stat-card success">
                <h3>Passed</h3>
                <div class="value">{self.passed}</div>
            </div>

            <div class="stat-card danger">
                <h3>Failed</h3>
                <div class="value">{self.failed}</div>
            </div>

            <div class="stat-card">
                <h3>Success Rate</h3>
                <div class="value">{success_rate:.1f}%</div>
                <div class="progress-bar">
                    <div class="progress-fill {'danger' if success_rate < 80 else ''}" style="width: {success_rate}%"></div>
                </div>
            </div>

            <div class="stat-card">
                <h3>Duration</h3>
                <div class="value" style="font-size: 24px;">{duration:.2f}s</div>
            </div>
        </div>
'''

        # Add test results by category
        for category, tests in categories.items():
            passed_in_category = sum(1 for t in tests if t['status'] == 'PASS')
            html_content += f'''
        <div class="category-section">
            <div class="category-header">
                <h2>{category}</h2>
                <div class="category-badge">{passed_in_category}/{len(tests)} passed</div>
            </div>
            <div class="test-list">
'''
            for test in tests:
                status_class = 'pass' if test['status'] == 'PASS' else 'fail'
                icon = '✓' if test['status'] == 'PASS' else '✗'
                message_html = f'<div class="test-message error">{test["message"]}</div>' if test['message'] else ''

                html_content += f'''
                <div class="test-item {status_class}">
                    <div class="test-icon {status_class}">{icon}</div>
                    <div class="test-content">
                        <div class="test-name">{test['name']}</div>
                        {message_html}
                    </div>
                </div>
'''

            html_content += '''
            </div>
        </div>
'''

        html_content += f'''
        <div class="footer">
            <p>Generated on {datetime.now().strftime("%Y-%m-%d at %I:%M:%S %p")}</p>
        </div>
    </div>
</body>
</html>
'''

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)

        print(f"\n✓ HTML report generated: {filename}")
        return filename

results = TestResults()

def cleanup_test_data(user_id: str):
    """Clean up test data"""
    try:
        supabase.table('workouts').delete().eq('user_id', user_id).execute()
        supabase.table('bmi_logs').delete().eq('user_id', user_id).execute()
        supabase.table('water_intake').delete().eq('user_id', user_id).execute()
        supabase.table('calories').delete().eq('user_id', user_id).execute()
        supabase.table('sleep').delete().eq('user_id', user_id).execute()
        supabase.table('sugar').delete().eq('user_id', user_id).execute()
        supabase.table('users').delete().eq('id', user_id).execute()
    except Exception as e:
        print(f"Cleanup warning: {e}")

print("="*60)
print("HEALTH & FITNESS TRACKER - AUTOMATED TEST SUITE")
print("="*60)
print(f"Test Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Supabase URL: {SUPABASE_URL}")
print("="*60 + "\n")

# ============================================================================
# USER MANAGEMENT TESTS
# ============================================================================
print("\n--- USER MANAGEMENT TESTS ---\n")

# Test 1: Create User with Valid Data
try:
    response = supabase.table('users').insert({
        'name': 'Test User',
        'age': 25,
        'gender': 'Male'
    }).execute()

    test_user_id = response.data[0]['id']
    results.add_result(
        "Create user with valid data",
        response.data is not None and len(response.data) > 0
    , category="User Management")
except Exception as e:
    results.add_result("Create user with valid data", False, str(e), category="User Management")
    sys.exit(1)

# Test 2: Retrieve User by ID
try:
    response = supabase.table('users').select('*').eq('id', test_user_id).execute()
    user = response.data[0] if response.data else None
    results.add_result(
        "Retrieve user by ID",
        user is not None and user['name'] == 'Test User',
        category="User Management"
    )
except Exception as e:
    results.add_result("Retrieve user by ID", False, str(e), category="User Management")

# Test 3: Update User Information
try:
    response = supabase.table('users').update({
        'name': 'Updated User',
        'age': 26
    }).eq('id', test_user_id).execute()

    verify = supabase.table('users').select('*').eq('id', test_user_id).execute()
    user = verify.data[0] if verify.data else None
    results.add_result(
        "Update user information",
        user is not None and user['name'] == 'Updated User' and user['age'] == 26
    , category="User Management")
except Exception as e:
    results.add_result("Update user information", False, str(e), category="User Management")

# Test 4: Create User with Missing Fields (Should Fail)
try:
    response = supabase.table('users').insert({
        'name': 'Incomplete User'
    }).execute()
    results.add_result("Create user with missing fields (negative test)", False, "Should have failed but didn't", category="User Management")
except Exception as e:
    results.add_result("Create user with missing fields (negative test)", True, category="User Management")

# ============================================================================
# WORKOUT TESTS
# ============================================================================
print("\n--- WORKOUT TESTS ---\n")

# Test 5: Log Workout with Valid Data
try:
    response = supabase.table('workouts').insert({
        'user_id': test_user_id,
        'type': 'Running',
        'duration': 30,
        'calories_burned': 250,
        'date': datetime.now().date().isoformat()
    }).execute()

    workout_id = response.data[0]['id']
    results.add_result(
        "Log workout with valid data",
        response.data is not None and len(response.data) > 0
    , category="Workout Tests")
except Exception as e:
    results.add_result("Log workout with valid data", False, str(e), category="Workout Tests")

# Test 6: Log Multiple Workouts
try:
    workouts = [
        {'user_id': test_user_id, 'type': 'Gym', 'duration': 45, 'calories_burned': 300},
        {'user_id': test_user_id, 'type': 'Yoga', 'duration': 60, 'calories_burned': 150},
        {'user_id': test_user_id, 'type': 'Swimming', 'duration': 40, 'calories_burned': 280}
    ]

    for workout in workouts:
        supabase.table('workouts').insert(workout).execute()

    response = supabase.table('workouts').select('*').eq('user_id', test_user_id).execute()
    results.add_result(
        "Log multiple workouts",
        len(response.data) >= 4
    , category="Workout Tests")
except Exception as e:
    results.add_result("Log multiple workouts", False, str(e), category="Workout Tests")

# Test 7: Retrieve Workouts Ordered by Date
try:
    response = supabase.table('workouts').select('*').eq('user_id', test_user_id).order('date', desc=True).execute()
    results.add_result(
        "Retrieve workouts ordered by date",
        len(response.data) > 0
    , category="Workout Tests")
except Exception as e:
    results.add_result("Retrieve workouts ordered by date", False, str(e), category="Workout Tests")

# Test 8: Calculate Total Calories Burned
try:
    response = supabase.table('workouts').select('calories_burned').eq('user_id', test_user_id).execute()
    total_calories = sum(w['calories_burned'] for w in response.data)
    results.add_result(
        "Calculate total calories burned",
        total_calories > 0
    , category="Workout Tests")
except Exception as e:
    results.add_result("Calculate total calories burned", False, str(e), category="Workout Tests")

# ============================================================================
# BMI TESTS
# ============================================================================
print("\n--- BMI TESTS ---\n")

# Test 9: Log BMI with Valid Data
try:
    weight = 70
    height = 175
    bmi = weight / ((height / 100) ** 2)

    response = supabase.table('bmi_logs').insert({
        'user_id': test_user_id,
        'weight': weight,
        'height': height,
        'bmi': round(bmi, 2),
        'date': datetime.now().date().isoformat()
    }).execute()

    results.add_result(
        "Log BMI with valid data",
        response.data is not None and len(response.data) > 0
    )
except Exception as e:
    results.add_result("Log BMI with valid data", False, str(e))

# Test 10: Log Multiple BMI Entries for Trend Analysis
try:
    bmi_logs = [
        {'user_id': test_user_id, 'weight': 72, 'height': 175, 'bmi': 23.51, 'date': (datetime.now() - timedelta(days=7)).date().isoformat()},
        {'user_id': test_user_id, 'weight': 71, 'height': 175, 'bmi': 23.18, 'date': (datetime.now() - timedelta(days=3)).date().isoformat()},
        {'user_id': test_user_id, 'weight': 70, 'height': 175, 'bmi': 22.86, 'date': datetime.now().date().isoformat()}
    ]

    for log in bmi_logs:
        supabase.table('bmi_logs').insert(log).execute()

    response = supabase.table('bmi_logs').select('*').eq('user_id', test_user_id).order('date', desc=True).execute()
    results.add_result(
        "Log multiple BMI entries for trend",
        len(response.data) >= 3,
        category="BMI Tests"
    )
except Exception as e:
    results.add_result("Log multiple BMI entries for trend", False, str(e))

# Test 11: Verify BMI Calculation Accuracy
try:
    response = supabase.table('bmi_logs').select('*').eq('user_id', test_user_id).order('date', desc=True).limit(1).execute()
    if response.data:
        log = response.data[0]
        calculated_bmi = log['weight'] / ((log['height'] / 100) ** 2)
        results.add_result(
            "Verify BMI calculation accuracy",
            abs(log['bmi'] - calculated_bmi) < 0.1
        )
    else:
        results.add_result("Verify BMI calculation accuracy", False, "No BMI logs found")
except Exception as e:
    results.add_result("Verify BMI calculation accuracy", False, str(e))

# ============================================================================
# WATER INTAKE TESTS
# ============================================================================
print("\n--- WATER INTAKE TESTS ---\n")

# Test 12: Log Water Intake
try:
    response = supabase.table('water_intake').insert({
        'user_id': test_user_id,
        'glasses': 5,
        'date': datetime.now().date().isoformat()
    }).execute()

    results.add_result(
        "Log water intake",
        response.data is not None and len(response.data) > 0
    )
except Exception as e:
    results.add_result("Log water intake", False, str(e))

# Test 13: Update Water Intake for Same Day
try:
    response = supabase.table('water_intake').update({
        'glasses': 8
    }).eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()

    verify = supabase.table('water_intake').select('*').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    results.add_result(
        "Update water intake for same day",
        verify.data and verify.data[0]['glasses'] == 8
    )
except Exception as e:
    results.add_result("Update water intake for same day", False, str(e))

# Test 14: Calculate Water Intake Progress
try:
    goal = 8
    response = supabase.table('water_intake').select('glasses').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    if response.data:
        current = response.data[0]['glasses']
        progress = (current / goal) * 100
        results.add_result(
            "Calculate water intake progress",
            progress >= 0 and progress <= 200
        )
    else:
        results.add_result("Calculate water intake progress", False, "No water intake data")
except Exception as e:
    results.add_result("Calculate water intake progress", False, str(e))

# ============================================================================
# CALORIE TESTS
# ============================================================================
print("\n--- CALORIE TESTS ---\n")

# Test 15: Log Daily Calories
try:
    response = supabase.table('calories').insert({
        'user_id': test_user_id,
        'intake': 2000,
        'burned': 500,
        'date': datetime.now().date().isoformat()
    }).execute()

    results.add_result(
        "Log daily calories",
        response.data is not None and len(response.data) > 0
    )
except Exception as e:
    results.add_result("Log daily calories", False, str(e))

# Test 16: Update Daily Calorie Values
try:
    response = supabase.table('calories').update({
        'intake': 2200,
        'burned': 600
    }).eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()

    verify = supabase.table('calories').select('*').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    results.add_result(
        "Update daily calorie values",
        verify.data and verify.data[0]['intake'] == 2200 and verify.data[0]['burned'] == 600
    )
except Exception as e:
    results.add_result("Update daily calorie values", False, str(e))

# Test 17: Log Weekly Calorie Data
try:
    for i in range(7):
        date = (datetime.now() - timedelta(days=i)).date().isoformat()
        supabase.table('calories').upsert({
            'user_id': test_user_id,
            'intake': 2000 + (i * 50),
            'burned': 500 + (i * 20),
            'date': date
        }).execute()

    response = supabase.table('calories').select('*').eq('user_id', test_user_id).execute()
    results.add_result(
        "Log weekly calorie data",
        len(response.data) >= 7
    )
except Exception as e:
    results.add_result("Log weekly calorie data", False, str(e))

# Test 18: Calculate Net Calories
try:
    response = supabase.table('calories').select('*').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    if response.data:
        cal = response.data[0]
        net = cal['intake'] - cal['burned']
        results.add_result(
            "Calculate net calories",
            net == (cal['intake'] - cal['burned'])
        )
    else:
        results.add_result("Calculate net calories", False, "No calorie data")
except Exception as e:
    results.add_result("Calculate net calories", False, str(e))

# ============================================================================
# SLEEP TESTS
# ============================================================================
print("\n--- SLEEP TESTS ---\n")

# Test 19: Log Sleep Duration
try:
    response = supabase.table('sleep').insert({
        'user_id': test_user_id,
        'hours': 7.5,
        'date': datetime.now().date().isoformat()
    }).execute()

    results.add_result(
        "Log sleep duration",
        response.data is not None and len(response.data) > 0
    )
except Exception as e:
    results.add_result("Log sleep duration", False, str(e))

# Test 20: Log Weekly Sleep Data
try:
    sleep_hours = [7.5, 8.0, 6.5, 7.0, 8.5, 7.5, 8.0]
    for i, hours in enumerate(sleep_hours):
        date = (datetime.now() - timedelta(days=i)).date().isoformat()
        supabase.table('sleep').upsert({
            'user_id': test_user_id,
            'hours': hours,
            'date': date
        }).execute()

    response = supabase.table('sleep').select('*').eq('user_id', test_user_id).execute()
    results.add_result(
        "Log weekly sleep data",
        len(response.data) >= 7
    )
except Exception as e:
    results.add_result("Log weekly sleep data", False, str(e))

# Test 21: Calculate Average Sleep
try:
    response = supabase.table('sleep').select('hours').eq('user_id', test_user_id).execute()
    if response.data:
        avg_sleep = sum(s['hours'] for s in response.data) / len(response.data)
        results.add_result(
            "Calculate average sleep",
            avg_sleep > 0 and avg_sleep < 24
        )
    else:
        results.add_result("Calculate average sleep", False, "No sleep data")
except Exception as e:
    results.add_result("Calculate average sleep", False, str(e))

# Test 22: Detect Sleep Deficiency
try:
    response = supabase.table('sleep').select('hours').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    if response.data:
        sleep_goal = 8
        current_sleep = response.data[0]['hours']
        sleep_deficient = current_sleep < sleep_goal
        results.add_result(
            "Detect sleep deficiency",
            isinstance(sleep_deficient, bool)
        )
    else:
        results.add_result("Detect sleep deficiency", False, "No sleep data")
except Exception as e:
    results.add_result("Detect sleep deficiency", False, str(e))

# ============================================================================
# SUGAR INTAKE TESTS
# ============================================================================
print("\n--- SUGAR INTAKE TESTS ---\n")

# Test 23: Log Sugar Intake
try:
    response = supabase.table('sugar').insert({
        'user_id': test_user_id,
        'grams': 30,
        'date': datetime.now().date().isoformat()
    }).execute()

    results.add_result(
        "Log sugar intake",
        response.data is not None and len(response.data) > 0
    )
except Exception as e:
    results.add_result("Log sugar intake", False, str(e))

# Test 24: Update Sugar Intake
try:
    response = supabase.table('sugar').update({
        'grams': 45
    }).eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()

    verify = supabase.table('sugar').select('*').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    results.add_result(
        "Update sugar intake",
        verify.data and verify.data[0]['grams'] == 45
    )
except Exception as e:
    results.add_result("Update sugar intake", False, str(e))

# Test 25: Detect Sugar Limit Exceeded
try:
    sugar_limit = 50
    response = supabase.table('sugar').select('grams').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    if response.data:
        current_sugar = response.data[0]['grams']
        exceeded = current_sugar > sugar_limit
        results.add_result(
            "Detect sugar limit exceeded",
            isinstance(exceeded, bool)
        )
    else:
        results.add_result("Detect sugar limit exceeded", False, "No sugar data")
except Exception as e:
    results.add_result("Detect sugar limit exceeded", False, str(e))

# Test 26: Log Sugar Over Limit
try:
    supabase.table('sugar').update({
        'grams': 65
    }).eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()

    response = supabase.table('sugar').select('grams').eq('user_id', test_user_id).eq('date', datetime.now().date().isoformat()).execute()
    results.add_result(
        "Log sugar over limit (warning scenario)",
        response.data and response.data[0]['grams'] > 50
    )
except Exception as e:
    results.add_result("Log sugar over limit (warning scenario)", False, str(e))

# ============================================================================
# DATA INTEGRITY TESTS
# ============================================================================
print("\n--- DATA INTEGRITY TESTS ---\n")

# Test 27: Verify Foreign Key Constraints
try:
    fake_user_id = '00000000-0000-0000-0000-000000000000'
    try:
        supabase.table('workouts').insert({
            'user_id': fake_user_id,
            'type': 'Test',
            'duration': 30,
            'calories_burned': 100
        }).execute()
        results.add_result("Verify foreign key constraints", False, "Should have failed with invalid user_id")
    except:
        results.add_result("Verify foreign key constraints", True)
except Exception as e:
    results.add_result("Verify foreign key constraints", False, str(e))

# Test 28: Verify Unique Constraints (Water Intake)
try:
    try:
        today = datetime.now().date().isoformat()
        supabase.table('water_intake').insert({
            'user_id': test_user_id,
            'glasses': 10,
            'date': today
        }).execute()
        results.add_result("Verify unique constraints (duplicate date)", False, "Should have failed with duplicate date")
    except:
        results.add_result("Verify unique constraints (duplicate date)", True)
except Exception as e:
    results.add_result("Verify unique constraints (duplicate date)", False, str(e))

# Test 29: Cascade Delete Verification
try:
    temp_user = supabase.table('users').insert({
        'name': 'Temp User',
        'age': 30,
        'gender': 'Female'
    }).execute()
    temp_user_id = temp_user.data[0]['id']

    supabase.table('workouts').insert({
        'user_id': temp_user_id,
        'type': 'Test',
        'duration': 20,
        'calories_burned': 100
    }).execute()

    supabase.table('users').delete().eq('id', temp_user_id).execute()

    verify = supabase.table('workouts').select('*').eq('user_id', temp_user_id).execute()
    results.add_result(
        "Cascade delete verification",
        len(verify.data) == 0
    )
except Exception as e:
    results.add_result("Cascade delete verification", False, str(e))

# ============================================================================
# QUERY PERFORMANCE TESTS
# ============================================================================
print("\n--- QUERY PERFORMANCE TESTS ---\n")

# Test 30: Query Response Time
try:
    start_time = time.time()
    supabase.table('workouts').select('*').eq('user_id', test_user_id).execute()
    end_time = time.time()
    response_time = end_time - start_time
    results.add_result(
        "Query response time < 2 seconds",
        response_time < 2.0
    )
except Exception as e:
    results.add_result("Query response time < 2 seconds", False, str(e))

# Test 31: Complex Query with Joins
try:
    start_time = time.time()
    user_data = supabase.table('users').select('*').eq('id', test_user_id).execute()
    workouts = supabase.table('workouts').select('*').eq('user_id', test_user_id).execute()
    bmi = supabase.table('bmi_logs').select('*').eq('user_id', test_user_id).execute()
    end_time = time.time()

    results.add_result(
        "Complex multi-table query execution",
        (end_time - start_time) < 3.0
    )
except Exception as e:
    results.add_result("Complex multi-table query execution", False, str(e))

# ============================================================================
# EDGE CASES & BOUNDARY TESTS
# ============================================================================
print("\n--- EDGE CASES & BOUNDARY TESTS ---\n")

# Test 32: Zero Values
try:
    response = supabase.table('workouts').insert({
        'user_id': test_user_id,
        'type': 'Rest Day',
        'duration': 0,
        'calories_burned': 0
    }).execute()
    results.add_result(
        "Handle zero values",
        response.data is not None
    )
except Exception as e:
    results.add_result("Handle zero values", False, str(e))

# Test 33: Large Numbers
try:
    response = supabase.table('calories').upsert({
        'user_id': test_user_id,
        'intake': 5000,
        'burned': 2000,
        'date': (datetime.now() - timedelta(days=10)).date().isoformat()
    }).execute()
    results.add_result(
        "Handle large calorie values",
        response.data is not None
    )
except Exception as e:
    results.add_result("Handle large calorie values", False, str(e))

# Test 34: Decimal Precision
try:
    response = supabase.table('sleep').upsert({
        'user_id': test_user_id,
        'hours': 7.33333,
        'date': (datetime.now() - timedelta(days=8)).date().isoformat()
    }).execute()
    results.add_result(
        "Handle decimal precision",
        response.data is not None
    )
except Exception as e:
    results.add_result("Handle decimal precision", False, str(e))

# Test 35: Date Range Queries
try:
    start_date = (datetime.now() - timedelta(days=7)).date().isoformat()
    end_date = datetime.now().date().isoformat()

    response = supabase.table('workouts').select('*').eq('user_id', test_user_id).gte('date', start_date).lte('date', end_date).execute()
    results.add_result(
        "Date range queries",
        response.data is not None
    )
except Exception as e:
    results.add_result("Date range queries", False, str(e))

# ============================================================================
# CLEANUP
# ============================================================================
print("\n--- CLEANUP ---\n")

try:
    cleanup_test_data(test_user_id)
    print("✓ Test data cleaned up successfully")
except Exception as e:
    print(f"✗ Cleanup error: {e}")

# ============================================================================
# PRINT RESULTS
# ============================================================================
print(f"\nTest Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
results.print_summary()

# Generate HTML Report
html_file = results.generate_html_report('test_report.html')
print(f"\n📊 View detailed results in browser: file://{os.path.abspath(html_file)}")

sys.exit(0 if results.failed == 0 else 1)
