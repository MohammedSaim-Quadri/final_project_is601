# IS601 Module 14: BREAD Functionality & E2E Testing

This project implements a FastAPI-based calculation application with **JWT Authentication** and full **BREAD (Browse, Read, Edit, Add, Delete)** functionality. It includes a complete frontend interface and automated End-to-End (E2E) testing using **Playwright**.

---

## Docker Hub Repository

**[Link to Docker Hub Repository](https://hub.docker.com/r/saimquadri/601_module14)**


---

## Features Implemented (Module 14)

### 1. BREAD Operations (Calculations)
The application now supports the full lifecycle of calculation data:
- **Browse:** View a list of all past calculations on the Dashboard.
- **Read:** Click "View" to see details of a specific calculation.
- **Edit:** Click "Edit" to modify input values (results auto-recalculate).
- **Add:** Create new calculations (Addition, Subtraction, Multiplication, Division).
- **Delete:** Remove calculations with a confirmation dialog.

### 2. Automated E2E Testing
- **Playwright Tests:** New browser-based tests (`tests/e2e/test_calculator_ui.py`) verify the entire UI flow:
  - Logging in.
  - Creating a calculation.
  - Editing inputs and verifying updates.
  - Deleting records and verifying removal.
  - Handling errors (e.g., Division by Zero).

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
🏃‍♂️ Running the Application
```
Start the Server:

```Bash

uvicorn app.main:app --reload
Access the App: Open your browser to: http://127.0.0.1:8000
```

## Running Tests
### 1. Run All Tests (Unit + Integration + E2E)
```Bash

pytest
```
### 2. Run BREAD UI Tests (Module 14 Specific)
To verify the frontend interactions (Login -> Add -> Edit -> Delete):

```Bash

pytest tests/e2e/test_calculator_ui.py
```

## CI/CD Pipeline
This repository uses GitHub Actions to:

Set up a Python 3.10 environment.

Spin up a Service Container (Postgres).

Run all tests (pytest).

Build and Push the Docker image to Docker Hub upon success.