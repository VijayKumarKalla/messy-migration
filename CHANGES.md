# CHANGES.md

##  Overview

This file outlines the key improvements made to the original legacy user management API in the `messy-migration` project. The focus was on improving security, code structure, maintainability, and developer experience — while ensuring the original functionality remains intact.

---

##  Major Issues Identified

1. **No separation of concerns**  
   - All business logic and routing were in a single file (`app.py`), tightly coupled with DB logic.
   
2. **Security vulnerabilities**  
   - Raw SQL queries with string interpolation were vulnerable to SQL injection.
   - Passwords were stored in plain text.
   - No input validation or hashing for sensitive user data.

3. **Poor response structure**  
   - Responses were returned as plain strings or Python lists, not JSON.
   - Missing proper HTTP status codes for error/success states.

4. **Unscalable structure**  
   - No modularity for utility functions or DB interactions.
   - Hard to test or maintain as the project grows.

5. **No automated tests**  
   - Project lacked any test coverage to ensure critical paths are safe during refactoring.

---

##  Changes Made

### 1.  **Modular Code Structure**
- Created a `create_app()` function inside `app/__init__.py` for cleaner app instantiation.
- Moved all route logic to `app/routes.py`.
- Isolated DB logic into `app/db.py` using a helper: `get_db_connection()`.

### 2.  **Security Improvements**
- **SQL Injection Protected**: All queries now use parameterized placeholders (`?`) instead of f-strings.
- **Password Hashing**: Introduced `hash_password()` using `hashlib.sha256` for secure storage.
- **Input Validation**: Added `validate_user_data()` to check for missing or malformed inputs (e.g., email regex).

### 3.  **Clean Response Design**
- All routes now return structured JSON using `jsonify(...)`.
- Proper HTTP status codes used (`200`, `201`, `400`, `401`, `404`, `500`).
- Consistent error handling using try/except blocks.

### 4.  **Test Coverage**
- Added `tests/test_routes.py` with `pytest` for core functionality:
  - Home route check
  - User creation
  - Login validation
- Introduced `pytest` fixture with `test_client()` for clean request simulation.

---

##  Technologies Used

- Python 3.11  
- Flask  
- SQLite  
- Pytest  

---





##  AI Usage Disclaimer

I used **ChatGPT (GPT-4, by OpenAI)** to support this project. Here’s how:

###  What I used it for:
- Planning folder structure and modular separation
- Generating boilerplate Flask patterns
- Writing regex-based email validators
- Guiding secure password hashing methods
- Clarifying error messages and best HTTP codes
- Writing example tests for `pytest`

###  What I *did not* rely on it for:
- Copy-pasting full implementations without review
- Generating all routes or logic blindly
- Fixing bugs without understanding

###  How I used it:
- Treated ChatGPT like a senior engineer I could ask for tips
- Verified all generated code by hand
- Debugged and improved many AI suggestions based on test failures and edge cases

---

## Summary

This refactor turned a fragile legacy script into a modular, secure, testable, and production-ready API — while keeping the functionality untouched. All improvements are pragmatic, documented, and future-proofed.

Thanks for reviewing the project!

