# Healthcare Worker Training and Scheduling System
## User Manual

### Version 1.0

---

# 1. Introduction

The Healthcare Worker Training and Scheduling System is a web-based application designed to help healthcare managers organize employee information, manage training requirements, schedule employee shifts, and receive AI-generated training recommendations.

The system combines employee management, training management, scheduling, and machine learning features into a single application. Information is stored using SQLite databases and CSV files to ensure data is retained between sessions.

---

# 2. System Requirements

Before using the application, ensure the following software is installed:

- Python 3.x
- Streamlit
- SQLite
- Required Python packages listed in `requirements.txt`

A stable internet connection is recommended when downloading the project and installing dependencies.

---

# 3. Installation Guide

## Step 1: Download the Project

Download the project repository from GitHub and extract the files to a local folder.

Open Command Prompt in the directory containing the project files.

---

## Step 2: Install Required Packages

Run the following command:

```bash
py -m pip install -r requirements.txt
```

This installs all required dependencies.

---

## Step 3: Start the Application

Run:

```bash
py -m streamlit run Home.py
```

Streamlit will launch the application and provide a local web address, typically:

```text
http://localhost:8501
```

Open the address in a web browser.

---

# 4. Navigating the Application

After launching the application, users can navigate between pages using the Streamlit sidebar navigation menu.

The system consists of four primary functional areas:

1. Employee Management
2. Training Management
3. Employee Scheduling
4. AI Training Recommendations

---

# 5. Employee Management

## Purpose

The Employee Management page allows managers to view and maintain employee information.

---

## Viewing Employees

To view employees:

1. Open the Employee Management page.
2. Review employee records displayed on screen.

Information displayed includes:

- Employee name
- Job role
- Department
- Email address

---

## Adding an Employee

To add a new employee:

1. Navigate to Employee Management.
2. Enter the employee's information.
3. Complete all required fields.
4. Click the Add Employee button.

If successful, the employee record will be saved to the database.

---

## Searching for Employees

To locate a specific employee:

1. Enter the employee's name into the search field.
2. Review matching results.

---

## Filtering by Department

To display employees from a specific department:

1. Select a department from the filter options.
2. The displayed employee list will update automatically.

---

# 6. Training Management

## Purpose

The Training Management page allows managers to maintain training records and training requirements.

---

## Viewing Available Training Courses

To view all training courses:

1. Navigate to Training Management.
2. Review the training records displayed.

Information may include:

- Training title
- Category
- Priority level
- Renewal period

---

## Adding a Training Course

To add a new training course:

1. Open the Training Management page.
2. Complete the training information form.
3. Submit the training information.

The new training record will be stored for future use.

---

## Searching Training Records

To search training records:

1. Enter a search term.
2. Review matching training courses.

---

## Filtering Training Records

Users may apply available filters to narrow displayed training information.

---

# 7. Employee Scheduling

## Purpose

The Scheduling page allows managers to assign employee work shifts while reducing scheduling conflicts.

---

## Creating a Schedule

To assign a work shift:

1. Open the Scheduling page.
2. Select an employee.
3. Enter the shift date.
4. Select the shift start time.
5. Select the shift end time.
6. Save the schedule.

The information is stored in the SQLite database.

---

## Viewing Existing Schedules

To review employee schedules:

1. Select an employee.
2. View previously saved schedule records.

---

## Schedule Conflict Prevention

The application prevents overlapping shifts for the same employee.

If a scheduling conflict exists:

- The schedule will not be saved.
- The user will be prompted to modify the schedule.

---

# 8. AI Training Recommendations

## Purpose

The AI Training Recommendation feature assists managers in deciding when employees should be assigned training.

The system analyzes historical training information using a machine learning model and estimates the likelihood that training will be completed on time.

---

## Generating a Recommendation

To request a recommendation:

1. Open the AI Training Recommendations page.
2. Select the appropriate employee or training information.
3. Generate a recommendation.
4. Review the prediction results.

---

## Recommendation Categories

The system may return one of the following recommendations:

### Assign Immediately

Indicates a high priority for assigning the training.

### Assign Soon

Indicates training should be assigned in the near future.

### Delay Assignment

Indicates immediate assignment may not be necessary.

Managers should consider organizational needs before making final training decisions.

---

# 9. Data Storage

The application uses multiple storage methods.

## SQLite Database

Used to store:

- Employee information
- Employee schedules

Employee schedules remain available after restarting the application.

---

## CSV Files

Used to store:

- Historical training information
- Training assignment records

---

# 10. Running Automated Tests

The project includes automated testing using pytest.

To execute tests:

```bash
py -m pytest -v
```

Current automated tests verify:

- Employee table creation
- Employee insertion
- Duplicate email prevention
- Employee data persistence
- Schedule table creation
- Schedule storage
- Schedule persistence
- Database relationships

---

# 11. Troubleshooting

## Application Fails to Start

Possible Solutions:

- Verify Python is installed.
- Confirm all dependencies are installed.
- Verify the command is executed from the project directory.

---

## Database Errors

Possible Solutions:

- Ensure database files are present.
- Restart the application.
- Verify write permissions for the project folder.

---

## Employee Data Not Appearing

Possible Solutions:

- Confirm the employee was successfully added.
- Refresh the page.
- Verify database connectivity.

---

## Schedules Not Saving

Possible Solutions:

- Check for overlapping schedules.
- Verify all required fields are completed.
- Ensure the selected employee exists.

---

# 12. Known Limitations

Current limitations include:

- Overnight shifts are not fully supported.
- Automated scheduling conflict tests are limited.
- AI recommendation testing is not fully implemented.
- Training assignments and scheduling integration can be improved.
- Duplicate training assignment handling requires enhancement.
- Performance optimization may be needed for larger datasets.

---

# 13. Future Improvements

Planned enhancements include:

- Expanded scheduling capabilities
- Enhanced reporting features
- Additional automated testing
- Improved AI recommendation validation
- Better integration between training assignments and employee schedules
- Increased scalability and performance

---

# 14. Support Information

For questions regarding the project, refer to the project repository documentation and associated design materials.

### Development Team

**Kevin Ruano**
- Interface Designer
- API Specifications
- Component Interface Definitions

**Kyrstin Henderson**
- Integration Lead
- AI Feature Integration

Shared Responsibilities:
- System diagrams
- Project coordination
