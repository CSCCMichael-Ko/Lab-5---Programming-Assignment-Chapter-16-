"""
Name: Michael Ko
File Name: Lab16_mko1-1.py
Class: CSCI-1511-W03L (Python Programming)
Professor: Travis Burke
Date: 12/06/2026
Purpose: Reads Ohio's monthly unemployment rate since 1976 from OHUR.csv.
Converts the date strings and creates a graph of the data. 
Starter Code: Based on the textbook (Chapter 16) as well the code within the Lecture (December 4th). 
"""

from pathlib import Path
import csv
from datetime import datetime
import matplotlib.pyplot as plt

"""Reading the CSV File"""
path = Path("OHUR.csv")
lines = path.read_text(encoding = 'utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)

"""Analyzing header row by printing date and unemployment rate columns"""
for index, column_header in enumerate(header_row):
    print(index, column_header)

"""Reads the dates and unemployment rates into two separate lists."""
dates, rates = [], []
for row in reader:
    current_date = None
    try:
        current_date = datetime.strptime(row[0], '%Y-%m-%d')
        rate = float(row[1])
    except ValueError:
        print(f"Missing data for {current_date}")
    else:
        dates.append(current_date)
        rates.append(rate)

"""Plotting the unemployment rates"""
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, rates, color = 'blue')

"""Formatting the plot"""
ax.set_title("Ohio Unemployment (by Month): 1976 - 2022", fontsize = 24)
ax.set_xlabel('Date', fontsize = 16)
fig.autofmt_xdate()
ax.set_ylabel("Unemp Rate", fontsize = 16)
ax.tick_params(labelsize = 16)

"""Saving the plot as an image file"""
plt.savefig('ohio_unemployment.png', bbox_inches = 'tight')
plt.show()