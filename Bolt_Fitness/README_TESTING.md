# Health & Fitness Tracker - Automated Testing Guide

## Overview
This document explains how to run the comprehensive automated test suite for the Health & Fitness Tracker application.

## Test Coverage

The test suite includes **35 comprehensive test scenarios** covering:

### 1. User Management Tests (4 tests)
- Create user with valid data
- Retrieve user by ID
- Update user information
- Negative test: Create user with missing fields

### 2. Workout Tests (4 tests)
- Log workout with valid data
- Log multiple workouts
- Retrieve workouts ordered by date
- Calculate total calories burned

### 3. BMI Tests (3 tests)
- Log BMI with valid data
- Log multiple BMI entries for trend analysis
- Verify BMI calculation accuracy

### 4. Water Intake Tests (3 tests)
- Log water intake
- Update water intake for same day
- Calculate water intake progress

### 5. Calorie Tests (4 tests)
- Log daily calories
- Update daily calorie values
- Log weekly calorie data
- Calculate net calories

### 6. Sleep Tests (4 tests)
- Log sleep duration
- Log weekly sleep data
- Calculate average sleep
- Detect sleep deficiency

### 7. Sugar Intake Tests (4 tests)
- Log sugar intake
- Update sugar intake
- Detect sugar limit exceeded
- Log sugar over limit (warning scenario)

### 8. Data Integrity Tests (3 tests)
- Verify foreign key constraints
- Verify unique constraints
- Cascade delete verification

### 9. Query Performance Tests (2 tests)
- Query response time validation
- Complex multi-table query execution

### 10. Edge Cases & Boundary Tests (4 tests)
- Handle zero values
- Handle large numbers
- Handle decimal precision
- Date range queries

## Prerequisites

### Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Required Environment Variables
The test script reads from your `.env` file:
- `EXPO_PUBLIC_SUPABASE_URL`
- `EXPO_PUBLIC_SUPABASE_ANON_KEY`

## Running the Tests

### Basic Execution
```bash
python test_fitness_app.py
```

### Make Script Executable (Linux/Mac)
```bash
chmod +x test_fitness_app.py
./test_fitness_app.py
```

### With Python 3 Explicitly
```bash
python3 test_fitness_app.py
```

## Understanding Test Results

### Success Output
```
✓ PASS: Test Name
```

### Failure Output
```
✗ FAIL: Test Name - Error message
```

### Summary Report
At the end of execution, you'll see:
```
============================================================
TEST SUMMARY
============================================================
Total Tests: 35
Passed: 35
Failed: 0
Success Rate: 100.0%
============================================================
```

## Test Data Management

### Automatic Cleanup
The test suite automatically:
1. Creates test data at the start
2. Runs all tests
3. Cleans up all test data at the end

### Manual Cleanup
If tests are interrupted, you can manually delete test users from the Supabase dashboard.

## What Each Test Category Validates

### User Management
- User creation, retrieval, and updates
- Data validation and error handling
- Required field enforcement

### Workout Logging
- Multiple workout types
- Duration and calorie tracking
- Historical data retrieval
- Aggregation calculations

### BMI Tracking
- Weight and height logging
- BMI calculation accuracy
- Trend analysis over time
- Data ordering

### Water Intake
- Daily water logging
- Same-day updates (upsert logic)
- Progress calculation against goals

### Calorie Tracking
- Intake and burned calories
- Net calorie calculation
- Weekly data aggregation
- Update operations

### Sleep Monitoring
- Sleep duration logging
- Average calculation
- Sleep deficiency detection
- Weekly patterns

### Sugar Intake
- Daily sugar logging
- Limit detection and warnings
- Update operations
- Boundary conditions

### Data Integrity
- Foreign key constraints
- Unique constraints
- Cascade delete operations
- Referential integrity

### Performance
- Query response times
- Complex query execution
- Database index effectiveness

### Edge Cases
- Zero and null value handling
- Large number support
- Decimal precision
- Date range filtering

## Troubleshooting

### Connection Errors
```
Error: Missing Supabase credentials in .env file
```
**Solution**: Ensure `.env` file exists with valid Supabase credentials.

### Import Errors
```
ModuleNotFoundError: No module named 'supabase'
```
**Solution**: Run `pip install -r requirements.txt`

### Test Failures
If tests fail, check:
1. Database tables are properly created
2. RLS policies allow public access
3. Supabase project is active
4. Network connectivity

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Run Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: python test_fitness_app.py
        env:
          EXPO_PUBLIC_SUPABASE_URL: ${{ secrets.SUPABASE_URL }}
          EXPO_PUBLIC_SUPABASE_ANON_KEY: ${{ secrets.SUPABASE_KEY }}
```

## Test Metrics

### Expected Performance
- Individual query time: < 2 seconds
- Complex multi-table queries: < 3 seconds
- Full test suite execution: < 30 seconds

### Coverage Goals
- All database tables: 100%
- All CRUD operations: 100%
- Common user workflows: 100%
- Edge cases: 80%+

## Contributing

When adding new features, please:
1. Add corresponding test cases
2. Follow existing test naming conventions
3. Include both positive and negative tests
4. Update this documentation

## Support

For issues or questions:
1. Check test output for specific error messages
2. Verify Supabase dashboard for data integrity
3. Review test code comments for expected behavior
