def validate_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False

def format_result(value, precision=6):
    """Format numeric result for display"""
    if isinstance(value, float):
        return f"{value:.{precision}g}"
    return str(value)