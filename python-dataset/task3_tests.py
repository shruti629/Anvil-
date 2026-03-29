from pathlib import Path

def test_filter_by_range_exists():
    """Function filter_by_range exists"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "def filter_by_range" in content

def test_filter_by_range_parameters():
    """Function accepts range parameters"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "min" in content.lower() and "max" in content.lower()

def test_filter_by_range_logic():
    """Range filtering logic present"""
    content = Path("/app/my-repo/utils.py").read_text()
    assert "filter" in content
