# System Testing Report

## Healthcare Worker Training and Scheduling System

**Prepared by:** Kevin Ruano  
**Testing Date:** December 5, 2026

## 1. Testing Overview

The purpose of this testing was to verify that the main features of our application work correctly. I performed automated and manual testing to check employee management, scheduling, training management, AI recommendations, and data persistence.

## 2. Automated Testing

The project uses pytest to perform automated database and scheduling tests.

| Test | Result |
|---|---|
| Employee table creation | Passed |
| Add employee | Passed |
| Duplicate email prevention | Passed |
| Employee data persistence | Passed |
| Scheduling table creation | Passed |
| Add employee schedule | Passed |
| Schedule persistence | Passed |
| Employee and schedule relationship | Passed |

### Testing Results

- Total tests: 8
- Tests passed: 8
- Tests failed: 0
- Test pass rate: 100%
- Test execution time: 0.25 seconds

These measurements were collected from an earlier local copy of the repository.

## 3. Code Coverage

The initial code coverage report showed 71% coverage, including the automated test files.

After excluding the test files, the measured coverage was 24% across the two application files identified in the report.

| File | Coverage |
|---|---:|
| Home.py | 0% |
| database/db_setup.py | 82% |
| Combined measured application coverage | 24% |

Additional automated testing is needed for the Streamlit pages, scheduling conflict validation, and AI recommendation features.

## 4. Manual Functional Testing

| Feature Tested | Result |
|---|---|
| Application launch | Passed |
| Employee creation | Passed |
| Employee search | Passed |
| Department filtering | Passed |
| Duplicate employee email prevention | Passed |
| Employee shift creation | Passed |
| Overlapping shift prevention | Passed |
| Training course creation | Passed |
| Training course search | Passed |
| Duplicate training prevention | Failed |
| AI recommendation generation | Passed |
| AI recommendation explanation | Passed |
| Newly created employee available in AI dropdown | Failed |
| Training assignment creation | Passed |
| Manager override of AI recommendation | Passed |
| Employee persistence after restart | Passed |
| Schedule persistence after restart | Passed |
| Training assignment persistence after restart | Passed |

## 5. Performance Testing

The automated tests completed in 0.25 seconds during the timing test.

| Test Activity | Execution Time |
|---|---:|
| Scheduling table setup | 0.03 seconds |
| Employee table setup | 0.02 seconds |
| Add employee test | 0.01 seconds |
| Add schedule test | 0.01 seconds |
| Duplicate email prevention test | 0.01 seconds |

These results measure automated test execution times and do not represent overall application response times.

## 6. AI Integration Testing

Three different employee and training combinations were tested. All three generated a Delay Assignment recommendation and displayed an explanation.

The application also allowed a manager to override the recommendation and successfully assign a training course.

Additional testing is needed to verify other recommendation outcomes and evaluate model accuracy.

## 7. Continuous Integration

The project uses GitHub Actions to automatically run tests when code is pushed or a pull request is created.

The reviewed workflow, run number 46, completed successfully on December 1, 2026.

- Total workflow duration: 34 seconds
- Testing job duration: 30 seconds
- Workflow status: Success

Continuous deployment was not verified during this review.

## 8. Issues Identified

During manual testing, I identified the following areas for improvement:

- Duplicate training courses can be added to the training catalog.
- Newly created employees do not appear in the AI recommendation dropdown.
- The AI prediction probability is not displayed in the user interface.
- Automated testing does not cover all application features.
- Additional AI recommendation scenarios and application performance testing are needed.

## 9. Conclusion

Overall, the main features of the application worked during testing. Employee management, work scheduling, conflict prevention, and training assignments performed as expected in the tested scenarios.

Testing also helped identify areas that could be improved in future versions. Adding more validation and automated tests would help improve the reliability and maintainability of the application.
