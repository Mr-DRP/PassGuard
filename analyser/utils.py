import math
import hashlib
import re
import requests

COMMON_PASSWORDS = [
    "password", "123456", "123456789", "qwerty", "abc123",
    "monkey", "1234567", "letmein", "trustno1", "dragon",
    "baseball", "iloveyou", "master", "sunshine", "ashley",
    "michael", "password1", "shadow", "123123", "654321",
    "superman", "qazwsx", "football", "welcome", "hello",
    "charlie", "donald", "admin", "passw0rd", "master123",
    "login", "princess", "starwars", "solo", "qwerty123",
    "welcome1", "1234", "12345", "password123", "admin123",
    "1qaz2wsx", "test", "guest", "111111", "000000",
    "p@ssw0rd", "changeme", "hunter2", "root", "toor",
]

KEYBOARD_PATTERNS = [
    "qwerty", "asdf", "zxcv", "1234", "4321",
    "qwertyuiop", "asdfghjkl", "zxcvbnm", "1qaz", "2wsx",
    "qazwsx", "abcdef", "abcdefgh",
]


def calculate_entropy(password):
    if not password:
        return 0.0
    charset = 0
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(not c.isalnum() for c in password):
        charset += 32
    if charset == 0:
        return 0.0
    return len(password) * math.log2(charset)


def detect_patterns(password):
    warnings = []
    lower = password.lower()
    for pattern in KEYBOARD_PATTERNS:
        if pattern in lower:
            warnings.append(f"Contains keyboard pattern: {pattern}")
    if re.search(r"(.)\1{2,}", password):
        warnings.append("Contains repeated characters (e.g., aaa)")
    for i in range(len(password) - 2):
        if password[i:i + 3].isdigit():
            nums = [int(c) for c in password[i:i + 3]]
            if nums[1] - nums[0] == 1 and nums[2] - nums[1] == 1:
                warnings.append("Contains sequential numbers")
                break
    return warnings


def check_dictionary(password):
    if password.lower() in COMMON_PASSWORDS:
        return True, "Password found in common passwords list"
    return False, "Not a commonly used password"


def check_hibp(password):
    """Check HIBP using k-anonymity — only first 5 chars of SHA-1 sent."""
    try:
        sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
        prefix, suffix = sha1[:5], sha1[5:]
        response = requests.get(
            f"https://api.pwnedpasswords.com/range/{prefix}", timeout=5
        )
        if response.status_code == 200:
            for line in response.text.splitlines():
                hash_suffix, count = line.split(":")
                if hash_suffix == suffix:
                    return True, f"Found in {count} data breaches!"
        return False, "Not found in known data breaches"
    except requests.RequestException:
        return False, "Could not check HIBP (network error)"


def get_strength(password):
    if not password:
        return {
            "score": 0, "label": "Empty", "entropy": 0,
            "warnings": [], "hibp_result": "", "suggestions": [],
        }

    score = 0
    suggestions = []

    entropy = calculate_entropy(password)
    if entropy >= 60:
        score += 3
    elif entropy >= 40:
        score += 2
    else:
        score += 1
        suggestions.append("Use a longer password with mixed character types")

    warnings = detect_patterns(password)
    if not warnings:
        score += 2
    else:
        suggestions.append("Avoid keyboard patterns and repeated characters")

    in_dict, _ = check_dictionary(password)
    if not in_dict:
        score += 1
    else:
        suggestions.append("Do not use common passwords")

    breached, hibp_msg = check_hibp(password)
    if not breached:
        score += 1
    else:
        suggestions.append("This password has been leaked — choose a different one")

    if score >= 6:
        label = "Strong"
    elif score >= 4:
        label = "Moderate"
    else:
        label = "Weak"

    return {
        "score": score,
        "label": label,
        "entropy": round(entropy, 1),
        "warnings": warnings,
        "hibp_result": hibp_msg,
        "breached": breached,
        "suggestions": suggestions,
    }
