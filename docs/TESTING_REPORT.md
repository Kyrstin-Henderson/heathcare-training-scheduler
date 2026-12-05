# System Testing Report

## Healthcare Worker Training and Scheduling System

Prepared by: Kevin Ruano  
Testing Date: December 5, 2026

## 1. Testing Overview

The purpose of this testing was to make sure the main features of our application worked correctly before the final project submission. I performed automated and manual testing on employee management, scheduling, training management, AI recommendations, and data storage.

During the initial testing, I found several issues that needed to be addressed. After making improvements and working with my teammate, I downloaded the latest merged version of the project and tested the main features again.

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

### Final Testing Results

- Total tests: 8
- Tests passed: 8
- Tests failed: 0
- Test pass rate: 100%
- Test execution time: 0.24 seconds
- Execution time with coverage enabled: 0.39 seconds

All eight automated tests passed after the latest changes were merged into the main branch.

## 3. Code Coverage

The final code coverage report showed 71% coverage when the automated test files were included.

After excluding the test files, the measured coverage was 24% across the two application files included in the report.

| File | Coverage |
|---|---:|
| Home.py | 0% |
| database/db_setup.py | 82% |
| test_database.py | 100% |
| test_scheduling.py | 100% |
| Overall reported coverage | 71% |
| Combined measured application coverage | 24% |

The current automated tests mainly focus on database functionality. Most Streamlit features were tested manually. Additional automated tests are needed for the user interface, training validation, scheduling conflicts, and AI recommendations.

The reported coverage does not include every application file.

## 4. Manual Functional Testing

I performed manual testing before and after the application improvements.

| Feature Tested | Initial Result | Retesting Result |
|---|---|---|
| Application launch | Passed | Passed |
| Employee creation | Passed | Passed |
| Employee search | Passed | Previously passed |
| Department filtering | Passed | Previously passed |
| Duplicate employee email prevention | Passed | Passed |
| Employee shift creation | Passed | Passed |
| Overlapping shift prevention | Passed | Passed |
| Training course creation | Passed | Passed after fix |
| Training course search | Passed | Previously passed |
| Duplicate training course prevention | Failed | Passed |
| Capitalization validation | Not tested | Passed |
| Whitespace validation | Not tested | Passed |
| AI recommendation generation | Passed | Passed |
| AI recommendation explanation | Passed | Passed |
| Newly created employee available in AI dropdown | Failed | Passed |
| AI probability display | Failed | Passed |
| Manual review for employees without history | Not tested | Passed |
| Training assignment creation | Passed | Passed |
| Duplicate active training assignment prevention | Not tested | Passed |
| Manager override of AI recommendation | Passed | Passed |
| Employee persistence after restart | Passed | Previously passed |
| Schedule persistence after restart | Passed | Previously passed |
| Training assignment persistence after restart | Passed | Previously passed |

The main issues identified during the initial testing were corrected and successfully retested.

## 5. Performance Testing

I performed additional performance testing to measure automated test execution time, AI prediction speed, and local server response time.

### Automated Test Performance

| Test Activity | Execution Time |
|---|---:|
| Complete automated test suite | 0.24 seconds |
| Slowest test setup | 0.04 seconds |
| Tests with code coverage enabled | 0.39 seconds |

### AI Prediction Performance

The AI model was tested using 100 repeated predictions.

| Measurement | Result |
|---|---:|
| Total predictions | 100 |
| Average response time | 5.33 ms |
| Minimum response time | 5.18 ms |
| Maximum response time | 6.05 ms |

### Local Application HTTP Performance

The local Streamlit server was tested using 20 HTTP requests.

| Measurement | Result |
|---|---:|
| Total requests | 20 |
| Average response time | 2.87 ms |
| Minimum response time | 1.50 ms |
| Maximum response time | 27.61 ms |

The results show that the tested operations responded quickly in the local development environment. These measurements do not include complete browser rendering time or cloud network latency.

## 6. AI Integration Testing

During initial testing, I noticed that newly created employees were not available in the AI recommendation dropdown. After reviewing the code, I found that the AI page was reading employee information from a CSV file instead of the SQLite database.

I updated the AI page to retrieve employee information directly from SQLite. This allowed newly created employees to appear in the dropdown.

I also added a manual review recommendation for employees without historical training records, displayed the predicted completion probability, and added duplicate training assignment validation.

### AI Recommendation Example

| Field | Result |
|---|---|
| Employee | Sarah Johnson |
| Training | HIPAA Compliance |
| Active historical trainings | 4 |
| Recommendation | Delay Assignment |
| On-time completion probability | 53.9% |

The same recommendation and probability were displayed in both the local and cloud versions of the application.

New employees without historical records received a Manual Review Required recommendation. A manager could still review the situation and assign training.

Additional testing is needed to evaluate model accuracy and other recommendation outcomes.

## 7. Continuous Integration and Cloud Deployment

The project uses GitHub Actions to automatically run tests when code is pushed or a pull request is created.

The automated checks passed during the review and merging of the project updates.

The application was also successfully deployed using Streamlit Community Cloud.

| Cloud Verification | Result |
|---|---|
| Home page | Passed |
| Employee Management page | Passed |
| Employee Scheduling page | Passed |
| Training Management page | Passed |
| AI Training Recommendations page | Passed |
| AI prediction consistency | Passed |
| Public access without login | Passed |

Public access was verified using Chrome Incognito mode.

Automatic redeployment following repository changes and long-term cloud data persistence have not been independently verified.

## 8. Issues Identified and Resolved

During testing, I identified several issues that needed improvement.

| Issue | Resolution | Status |
|---|---|---|
| Duplicate training courses | Added training name validation | Resolved |
| New employees missing from AI page | Connected the AI page to SQLite | Resolved |
| AI probability not displayed | Added probability display | Resolved |
| Duplicate active training assignments | Added assignment validation | Resolved |
| Missing historical records for new employees | Added manual review recommendation | Resolved |
| Potential duplicate assignment IDs after record deletion | Restored maximum ID plus one logic | Addressed through peer review |

The fixes were tested manually, and all eight existing automated regression tests continued to pass.

## 9. GitHub Contributions and Peer Code Review

I used GitHub pull requests to document my testing results and application improvements.

| Pull Request | Contribution | Status |
|---|---|---|
| #10 | System testing and performance report | Merged |
| #11 | AI employee integration and training assignment validation | Merged |
| #12 | Duplicate training course validation | Merged |
| #14 | Peer review of updated training assignment page | Merged |

During my review of pull request #14, I noticed that the assignment ID generation could create duplicate IDs if records were deleted. I suggested restoring the previous method that uses the highest existing assignment ID plus one.

My teammate accepted the feedback, corrected the code, and removed temporary testing records from the CSV file. I reviewed the corrections and approved the changes.

This process helped improve the application and gave us an opportunity to practice peer code review.

## 10. Remaining Limitations and Future Improvements

Although the tested features worked successfully, there are still areas that could be improved.

- Increase automated test coverage for the Streamlit pages.
- Add automated tests for training course and assignment validation.
- Evaluate AI model accuracy using additional test data.
- Test application performance with larger datasets and multiple users.
- Verify long-term cloud data persistence.
- Verify automatic deployment after GitHub updates.
- Address Streamlit deprecation warnings and AI model feature-name warnings.
- Add authentication and access controls before using the application with real healthcare employee information.

## 11. Conclusion

Overall, the testing helped me identify problems that were not caught by the original automated tests. After reviewing the code and working with my teammate, we were able to correct the main issues and improve the application.

All eight automated tests passed after the changes were merged. The application was also successfully deployed to Streamlit Cloud, and the AI recommendation feature produced the same results in both environments.

This project helped me gain more experience with software testing, debugging, database integration, performance testing, GitHub Actions, and peer code review.
