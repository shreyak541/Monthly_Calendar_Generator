# Monthly Calendar Generator

This Python script generates and displays a **monthly calendar** for any given month and year.  
It uses **Zeller’s Congruence** to determine the weekday of the first day of the month and prints a formatted calendar.

---

## What Is a Calendar Generator?

A calendar generator is a program that arranges days of a month into a week-based grid.  
This script handles:
- Leap years (February = 29 days)
- Correct weekday alignment for any month and year

---

## How It Works

1. User enters **month** and **year**.  
2. The program:
   - Calculates days in the month (handles leap years).  
   - Uses **Zeller’s Congruence** to compute the first weekday.  
   - Prints a header row (`Sun Mon Tue ... Sat`).  
   - Fills in the dates aligned under the correct weekday.  

3. Outputs the formatted calendar.

---

## How to Run

Save the file as `monthly_calendar_generator.py` and run it:

```bash
python monthly_calendar_generator.py


