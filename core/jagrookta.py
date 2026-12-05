from datetime import date
from core import daily

def is_day(d=None):
    d = d or daily.today()
    return d.weekday() == 2 and d.day <= 7  # first Wednesday

def next_day(d=None):
    d = d or daily.today()
    y, m = d.year, d.month
    while True:
        first = date(y, m, 1)
        day = first.replace(day=1 + (2 - first.weekday()) % 7)
        if day >= d:
            return day
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
