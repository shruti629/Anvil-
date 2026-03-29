from pathlib import Path

def test_parse_json_exists():
    """Function parse_json exists"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "def parse_json" in content

def test_parse_json_imports():
    """JSON module imported"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "import json" in content

def test_parse_json_error_handling():
    """Error handling present"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "try" in content and "except" in content
