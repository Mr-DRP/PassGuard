import secrets
import string


def generate_password(length=16, use_symbols=True, use_numbers=True, use_upper=True):
    """Generate a cryptographically secure password using the secrets module."""
    if length < 8:
        length = 8
    if length > 128:
        length = 128

    chars = string.ascii_lowercase
    guaranteed = [secrets.choice(string.ascii_lowercase)]

    if use_upper:
        chars += string.ascii_uppercase
        guaranteed.append(secrets.choice(string.ascii_uppercase))
    if use_numbers:
        chars += string.digits
        guaranteed.append(secrets.choice(string.digits))
    if use_symbols:
        safe_symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        chars += safe_symbols
        guaranteed.append(secrets.choice(safe_symbols))

    remaining = length - len(guaranteed)
    rest = [secrets.choice(chars) for _ in range(remaining)]

    password_list = guaranteed + rest
    secrets.SystemRandom().shuffle(password_list)
    return "".join(password_list)
