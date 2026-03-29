"""Data utilities module"""

def parse_csv(data):
    """Parse CSV data"""
    if not data:
        return []
    lines = data.strip().split('\n')
    rows = [line.split(',') for line in lines if line]
    return rows

def filter_data(items, key, value):
    """Filter items by key-value pair"""
    return [item for item in items if item.get(key) == value]
