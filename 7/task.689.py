import sys
from datetime import date, timedelta

def read_date(line):
    day, month, year = map(int, line.split())
    return day, month, year

def next_day(day, month, year):
    current_date = date(year, month, day)
    return current_date + timedelta(days=1)

lines = sys.stdin.read().splitlines()
for line in lines:
    if line.strip():
        day, month, year = read_date(line)
        result = next_day(day, month, year)
        print(f"{result.year}-{result.month}-{result.day}")
