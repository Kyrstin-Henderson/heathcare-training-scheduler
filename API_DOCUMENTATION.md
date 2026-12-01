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
| employee_name | String | Employee full name |
| role | String | Employee job title |
| department | String | Employee department |
| email | String | Employee email address |

### Operations

#### Add Employee
Creates a new employee record.

**Inputs**
- employee_name
- role
- department
- email

**Output**
- Success confirmation
- Database record created

#### Search Employee
Retrieves employee records matching a search term.

**Input**
- employee_name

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
| training_name | String | Training course title |
| category | String | Training category |
| priority | String | Training priority level |
| renewal_period | Integer | Renewal period in months |

### Operations

#### Add Training

**Input**
- training_name
- category
- priority
- renewal_period

**Output**
- Training successfully added

#### View Trainings

**Output**
- List of available training courses

#### Search Trainings

**Input**
- Search keyword

**Output**
- Matching training records

---

# Scheduling Component

## Purpose
Provides employee shift scheduling while preventing schedule conflicts.

### Input Parameters

| Parameter | Type | Description |
|------------|---------|-------------|
| employee_id | Integer | Employee identifier |
| shift_date | Date | Scheduled work date |
| start_time | Time | Shift start time |
| end_time | Time | Shift end time |

### Operations

#### Create Schedule

**Input**
- employee_id
- shift_date
- start_time
- end_time

**Output**
- Schedule saved successfully

#### View Schedule

**Input**
- employee_id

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
| employee_training_history | Dataset | Historical training records |
| employee_information | Dataset | Employee data |
| training_attributes | Dataset | Information about training requirements |

### Operations

#### Generate Recommendation

**Input**
- Employee information
- Training information
- Historical completion data

**Output**
- Completion probability score
- Recommendation category

### Recommendation Categories
- Assign Immediately
- Assign Soon
- Delay Assignment

---

# Database Interface

## Employee Table

| Field | Type |
|---------|---------|
| employee_id | Integer |
| employee_name | Text |
| role | Text |
| department | Text |
| email | Text |

## Schedule Table

| Field | Type |
|---------|---------|
| schedule_id | Integer |
| employee_id | Integer |
| shift_date | Date |
| start_time | Time |
| end_time | Time |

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
