# Advanced Calculator Application

## 📌 Project Overview

This project is a modular, production-grade command-line calculator built in Python.  
It implements multiple design patterns, persistent history management, robust error handling, automated testing with high coverage, and CI/CD integration using GitHub Actions.

The application supports advanced arithmetic operations, undo/redo functionality, logging, automatic history saving, and configurable runtime behavior using environment variables.

---

## 🧠 Design Patterns Implemented

### 1️⃣ Factory Pattern
Used to dynamically create operation objects based on user input.
- Centralized operation creation
- Eliminates large conditional logic
- Easily extendable for new operations

### 2️⃣ Memento Pattern
Implements undo and redo functionality.
- Stores history snapshots
- Maintains separate undo and redo stacks
- Restores previous states without mutating current objects

### 3️⃣ Observer Pattern
Used for logging and auto-save behavior.
- LoggingObserver logs all calculations
- AutoSaveObserver persists history automatically using pandas
- Observers react to calculation events without tight coupling

---

## 🚀 Features

### ✔ Supported Operations

- add  
- subtract  
- multiply  
- divide  
- power  
- root  
- modulus  
- int_divide  
- percent  
- abs_diff  

Each operation accepts exactly two numeric inputs.

---

### ✔ Undo / Redo
- Reverts last calculation  
- Restores undone calculations  
- Proper stack-based state management  

---

### ✔ History Management
- Stores calculation objects  
- Configurable maximum history size  
- Save and load from CSV using pandas  

---

### ✔ Logging
- All calculations logged using Python logging module  
- Logs stored in configurable directory  

---

### ✔ Environment Configuration (.env)

The application loads configuration values using python-dotenv.

Example `.env`:

CALCULATOR_LOG_DIR=logs  
CALCULATOR_HISTORY_DIR=history  
CALCULATOR_MAX_HISTORY_SIZE=100  
CALCULATOR_AUTO_SAVE=true  
CALCULATOR_PRECISION=4  
CALCULATOR_MAX_INPUT_VALUE=1000000  
CALCULATOR_DEFAULT_ENCODING=utf-8  

---

## 🖥 Command-Line Interface (REPL)

Run the calculator:

python -c "from app.calculator_repl import run; run()"

Available commands:

- add  
- subtract  
- multiply  
- divide  
- power  
- root  
- modulus  
- int_divide  
- percent  
- abs_diff  
- history  
- undo  
- redo  
- exit  

---

## 🧪 Testing

The project uses pytest and pytest-cov.

Run tests:

pytest

Run with coverage enforcement:

pytest --cov=app --cov-fail-under=90

✔ ≥ 90% total coverage  
✔ Core logic coverage near 100%  

---

## 🔁 Continuous Integration (CI)

GitHub Actions automatically:

- Installs dependencies  
- Runs test suite  
- Enforces 90% coverage threshold  
- Fails build if coverage drops below requirement  

Workflow file location:

.github/workflows/python-app.yml

---

## 📂 Project Structure

FinalCal/
│
├── app/
│   ├── calculator.py
│   ├── calculator_repl.py
│   ├── calculation.py
│   ├── calculator_config.py
│   ├── calculator_memento.py
│   ├── exceptions.py
│   ├── history.py
│   ├── input_validators.py
│   ├── logger.py
│   ├── observers.py
│   └── operations.py
│
├── tests/
├── .github/workflows/
├── requirements.txt
├── pytest.ini
└── README.md

---

## 🛠 Installation

Clone repository:

git clone <repository-url>  
cd advanced-calculator  

Create virtual environment:

python3 -m venv venv  
source venv/bin/activate  

Install dependencies:

pip install -r requirements.txt  

---

## 🧩 Error Handling

Custom exceptions implemented:

- OperationError  
- ValidationError  
- HistoryError  

The application gracefully handles:

- Division by zero  
- Invalid operation names  
- Non-numeric input  
- Input exceeding configured limits  

---

## 📈 Code Quality Principles

- DRY principle applied  
- Modular architecture  
- Separation of concerns  
- High test coverage  
- CI enforcement  
- Clean commit structure  

---