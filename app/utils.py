import hashlib
import re

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def validate_user_data(name, email, password):
    if not name or not email or not password:
        return False, "All fields are required"

    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    if not re.match(email_regex, email):
        return False, "Invalid email format"

    return True, None
