# Healthcare Worker Training and Scheduling System
## API Documentation

### Version
1.0

### Overview
The Healthcare Worker Training and Scheduling System is a Streamlit-based web application that assists healthcare managers with employee management, training tracking, shift scheduling, and AI-driven training recommendations. The application uses SQLite for persistent storage and scikit-learn for predictive analytics. 【1-3718ca】

---

# System Components

## Employee Management Component

### Purpose
Provides functionality for creating, searching, filtering, and viewing employee records.

### Input Parameters

| Parameter | Type | Description |
|------------|---------|-------------|
| name | Text | Employee full name |
| role | Text | Employee job title |
| department | Text | Employee department |
| email | Text | Employee email address |

### Operations

#### Add Employee
Creates a new employee record.

**Inputs**
- name
- role
- department
- email

**Output**
- Success confirmation or error message
- Database record created

#### Search Employee
Retrieves employee records matching a search term.

**Input**
- name

**Output**
- Matching employee records

#### Filter Employees
Retrieves employees by department.

**Input**
- department

**Output**
- List of employees in selected department

---

# Training Management Component

## Purpose
Manages training courses and training requirements for employees.

### Input Parameters

| Parameter | Type | Description |
|------------|---------|-------------|
| training_name | Text | Training course title |
| duration_hours | Integer | Trainkng Duration in hours |
| category | Text | Training category |
| renewal_period_days | Integer | Renewal period in days |
| priority | Text | Training priority level |

### Operations

#### Add Training

**Input**
- training_name
- duration_hours
- category
- renewal_period_days
- priority

**Output**
- Sucess conformation or error message
- Database record created 

#### Training Catalog

**Output**
- List of available training courses

#### Search Trainings

**Input**
- Search keyword

**Output**
- Matching training records

#### Filter Trainings
Retrieves training by category.

**Input**
- category

**Output**
- List of trainings in the selected category

---

# Scheduling Component

## Purpose
Provides employee shift scheduling while preventing schedule conflicts.

### Input Parameters

| Parameter | Type | Description |
|------------|---------|-------------|
| employee_id | Integer | Employee identifier |
| shift_date | Text | Scheduled work date |
| start_time | Text | Shift start time |
| end_time | Text | Shift end time |
| department | Text | Employee department |

### Operations

#### Create new Schedule

**Input**
- employee_id
- shift_date
- start_time
- end_time
- department

**Output**
- Success confirmation or error message

#### View Schedule

**Output**
- Employee schedule records

#### Conflict Validation

**Input**
- Proposed scheduling information

**Output**
- Validation result indicating whether the shift conflicts with an existing schedule

---

# AI Training Recommendation Component

## Purpose
Uses historical training information and machine learning predictions to estimate the likelihood that an employee will complete training on time. 【1-3718ca】

### Input Parameters

| Parameter | Type | Description |
|------------|---------|-------------|
| employees | csv file | Employee data |
| training_data | csv file | Training data |
| historical_training_data | csv file | Historical training data |

### Operations

#### Generate Recommendation

**Input**
- Employee name
- Training name
- Historical training data

**Output**
- Completion probability score
- Recommendation message

### Recommendation Categories
- Assign Immediately
- Assign Soon
- Delay Assignment

---

# Database Interface

## Employee Table

| Field | Type |
|---------|---------|
| id | Integer Primary Key |
| name | Text |
| role | Text |
| department | Text |
| email | Text |

## Schedule Table

| Field | Type |
|---------|---------|
| id | Integer Primary Key |
| employee_id | Integer Foreign Key|
| shift_date | Text |
| start_time | Text |
| end_time | Text |
| department | Text |

## Training Table

| Field | Type |
|---------|---------|
| id | Integer Primary Key |
| training_name | Text |
| duration_hours | Integer |
| category | Text |
| renewal_period_days | Integer |
| priority | Text |

### Relationships

- One employee may have multiple schedules.
- Each schedule belongs to one employee.
- Employee records are referenced when creating schedules.

---

# Error Handling

### Employee Errors
- Duplicate email address
- Missing required fields

### Scheduling Errors
- Invalid schedule information
- Schedule conflicts
- Employee not found

### Training Errors
- Missing training information
- Invalid renewal period

---

# Testing Coverage

Automated testing currently validates:

- Employee table creation
- Employee insertion
- Duplicate email prevention
- Data persistence
- Schedule table creation
- Schedule storage
- Schedule persistence
- Database relationships

The project uses pytest and GitHub Actions for automated testing. 【1-3718ca】
