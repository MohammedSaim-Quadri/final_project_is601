# IS601 Final Project: Calculator App with User Profiles

This project is a full-stack web application built with **FastAPI** and **SQLAlchemy**. It features a complete **BREAD (Browse, Read, Edit, Add, Delete)** system for managing calculations and a secure **User Profile Management** system. The application is fully containerized using **Docker** and tested end-to-end with **Playwright**.

---

## Docker Hub Repository

**[Link to Docker Hub Repository](https://hub.docker.com/r/saimquadri/601_finalproj)**
*(Note: Ensure this link points to your actual Docker Hub repo)*

---

## Features Implemented

### 1. User Profile Management (Final Project Feature)
A complete system for users to manage their account details securely:
- **Edit Profile:** Users can update their First Name, Last Name, Email, and Username via a dedicated Profile page (`/profile`).
- [cite_start]**Change Password:** Secure password change functionality that requires verification of the *current* password before hashing and saving the *new* password[cite: 147].
- **Live Updates:** The frontend UI updates instantly upon successful changes without requiring a full page reload.

### 2. BREAD Operations for Calculations (Module 14)
The application supports the full lifecycle of calculation data:
- [cite_start]**Browse:** View a list of all past calculations on the Dashboard[cite: 546].
- [cite_start]**Read:** Click "View" to see details of a specific calculation[cite: 534].
- [cite_start]**Edit:** Click "Edit" to modify input values (results auto-recalculate)[cite: 535].
- [cite_start]**Add:** Create new calculations (Addition, Subtraction, Multiplication, Division)[cite: 544].
- [cite_start]**Delete:** Remove calculations with a confirmation dialog[cite: 551].

### 3. Automated E2E Testing
- **Playwright Tests:** Comprehensive browser-based tests verify the entire user journey:
  - `tests/e2e/test_profile_ui.py`: Verifies updating profile info and the security flow of changing passwords.
  - `tests/e2e/test_calculator_ui.py`: Verifies the full BREAD flow for calculations.

---

## Project Setup & Installation

### 1. Environment Setup (Python 3.10)
**Important:** This project requires **Python 3.10** to avoid compatibility issues with `distutils`/`passlib`.

```bash
# Clone the repository
git clone <repository-url>
cd <repository-directory>

# Create virtual environment (Python 3.10)
python3.10 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers (Required for tests)
playwright install
```

### 2. Database Setup
Ensure Docker is running, then start the database container:

```Bash

docker-compose up -d db
```

## Running the Application

### 1.Start the Server:
```Bash

uvicorn app.main:app --reload
```

### 2. Access the App: Open your browser to: http://127.0.0.1:8000

## Running Tests
### 1. Run All Tests (Unit + Integration + E2E)
```Bash

pytest
```

### 2. Run Specific E2E Tests
To verify the new User Profile feature:

```Bash

pytest tests/e2e/test_profile_ui.py
```
To verify the Calculation BREAD flow:

```Bash

pytest tests/e2e/test_calculator_ui.py
```

## CI/CD Pipeline
This repository uses GitHub Actions to:

1. Set up a Python 3.10 environment.

2. Spin up a Service Container (Postgres).

3. Run all tests (pytest) to ensure code quality.

4. Build and Push the Docker image to Docker Hub automatically upon success.