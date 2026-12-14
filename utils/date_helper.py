from datetime import date, timedelta


def days_ago(n: int) -> date:
    """Return a date n days before today (avoids hardcoded calendar cells)."""
    return date.today() - timedelta(days=n)
