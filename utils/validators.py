
def validate_email(email):

    if not email or not email.strip():
        return False

    if len(email) < 10:
        return False

    if len(email) > 30000:
        return False

    return True
