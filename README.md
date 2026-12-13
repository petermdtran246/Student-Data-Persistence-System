# Student Data Persistence System (Python OOP & Pickle)

A lightweight student management and serialization system built in Python to demonstrate **Object-Oriented Programming (OOP)**, **Binary File Persistence (`pickle`)**, and **Defensive Programming**.

---

## Key Concepts Demonstrated

* **Encapsulation & Strict Validation (`Student`):** Enforces data integrity at object creation (`__init__`) by sanitizing string inputs (`.strip()`) and validating GPA boundaries (`0.0 <= gpa <= 4.0`).
* **Object Serialization (`pickle`):** Serializes live Python `Student` instances directly into binary streams (`"wb"`) and deserializes them (`"rb"`) with all attributes and methods (`.is_honors()`, `__repr__()`) preserved intact.
* **Defensive Programming & Type Guards:**
  * Verifies container and element types via `isinstance()` before writing to disk (`TypeError`).
  * Gracefully handles missing storage files on initial startup by catching `FileNotFoundError` and returning an empty list (`[]`).
* **Automated Unit Testing (AAA Pattern):** Built-in test suite structured around **Arrange–Act–Assert** covering round-trip serialization, missing-file fallback, and invalid input rejection.

---

## Architecture Overview

```text
Student (Domain Model)
├── __init__(name, student_id, gpa)   # Sanitizes strings & validates GPA (0.0 - 4.0)
├── is_honors()                       # Returns True if GPA >= 3.5
└── __repr__()                        # Developer-friendly object representation

Persistence Layer (pickle)
├── save_students(student_list, filename)   # Type-checks list & serializes via 'wb'
└── load_students(filename)                 # Deserializes via 'rb' (returns [] if missing)
```

---

## Usage Example

```python
from student_persistence import Student, save_students, load_students

# 1. Create validated Student instances
s1 = Student("Peter", "S001", 3.8)
s2 = Student("Cecilia", "S002", 3.5)

# 2. Persist objects to a binary file
save_students([s1, s2], "students.pkl")

# 3. Reload objects from disk with methods intact
loaded_students = load_students("students.pkl")
for student in loaded_students:
    print(student, "| Honors:", student.is_honors())
```

---

## Running the Tests

The project includes a self-contained unit test suite verifying serialization integrity, missing-file handling, and type guards:

```bash
python student_persistence.py
```

**Expected Output:**
```text
Test 1 (Save & Load): PASSED
Test 2 (Missing File): PASSED
Test 3 (Invalid Input): PASSED
```

---

## Tech Stack

* **Language:** Python 3.x (Standard Library `pickle` — zero external dependencies)
