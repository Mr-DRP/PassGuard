import pytest
from analyser.utils import calculate_entropy, detect_patterns, get_strength


def test_entropy_short_password():
    """Short passwords should have low entropy."""
    entropy = calculate_entropy("abc")
    assert entropy < 20


def test_entropy_long_password():
    """Long complex passwords should have high entropy."""
    entropy = calculate_entropy("X#9kL!mP2$qW7@nR")
    assert entropy >= 60


def test_pattern_detection():
    """qwerty123 should trigger pattern warnings."""
    warnings = detect_patterns("qwerty123")
    assert len(warnings) > 0


def test_weak_password_label():
    """Common password should be labelled Weak."""
    result = get_strength("password")
    assert result["label"] == "Weak"
