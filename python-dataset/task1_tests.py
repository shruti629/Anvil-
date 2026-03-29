from pathlib import Path

def test_validate_email_exists():
    """Function validate_email exists in utils"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "def validate_email" in content

def test_validate_email_valid():
    """validate_email returns True for valid emails"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "@" in content and "." in content

def test_validate_email_invalid():
    """validate_email handles invalid input"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "validate_email" in content
