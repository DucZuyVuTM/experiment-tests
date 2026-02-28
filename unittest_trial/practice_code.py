from datetime import datetime


def service_100(current_time=None):
    """Возвращает текущее время."""
    if current_time is None:
        current_time = datetime.now()
    return current_time
