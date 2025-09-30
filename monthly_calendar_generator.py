# Days in each month (Feb = 28, leap years handled separately)
MONTH_DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
DAY_NAMES = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def first_day_of_month(month, year):
    """
    Zeller's Congruence to find weekday of first day.
    Returns 0=Sunday, 1=Monday, ..., 6=Saturday
    """
    d = 1  # first day of the month
    m = month
    y = year
    if m < 3:
        m += 12
        y -= 1
    K = y % 100
    J = y // 100
    h = (d + (13*(m+1))//5 + K + K//4 + J//4 + 5*J) % 7
    # Zeller's output: 0=Saturday, 1=Sunday,...6=Friday
    # Convert to 0=Sunday
    return (h + 6) % 7

def print_calendar(month, year):
    """Print calendar of the given month/year."""
    # Determine number of days
    days_in_month = MONTH_DAYS[month-1]
    if month == 2 and is_leap(year):
        days_in_month = 29

    # header
    print(f"\n     Calendar for {month}/{year}\n")
    print(" ".join(DAY_NAMES))

    # Find first day
    first_day = first_day_of_month(month, year)

    # leading spaces
    print("    " * first_day, end="")

    # days
    day = 1
    while day <= days_in_month:
        print(f"{day:>3} ", end="")
        if (first_day + day) % 7 == 0:
            print()
        day += 1
    print("\n")

print("                   Monthly Calendar Generator               ")
print("------------------------------------------------------------")

try:
    month = int(input("\nEnter month (1-12): "))
    year = int(input("Enter year: "))
    if 1 <= month <= 12 and year > 0:
        print_calendar(month, year)
    else:
        print("Invalid month/year.")
except ValueError:
    print("Please enter numeric month and year.")
