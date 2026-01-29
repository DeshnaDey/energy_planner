# backend/services/error_handler.py

def safe_execute(func, *args, **kwargs):
    """
    Executes a function safely and captures errors.
    Returns (result, error).
    """
    try:
        return func(*args, **kwargs), None
    except Exception as e:
        return None, str(e)
