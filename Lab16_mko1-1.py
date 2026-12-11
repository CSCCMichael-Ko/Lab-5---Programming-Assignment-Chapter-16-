from pathlib import Path
import csv
from datetime import datetime

import matplotlib.pyplot as plt

path = Path("OHUR.csv")
lines = path.read_text(encoding='utf-8').splitlines()

reader = csv.reader(lines)
header_row = next(reader)
# print(header_row)

# for index, column_header in enumerate(header_row):
#     print(index, column_header)

dates, rates = [], []
for row in reader:
    current_date = datetime.strptime(row[0], '%Y-%m-%d')
    rate = float(row[1])
    dates.append(current_date)
    rates.append(rate)

# print(rates)

# plot the unemployment rates
plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()
ax.plot(dates, rates, color='blue')

# format plot
ax.set_title("Ohio Unemployment (by Month): 1976 - 2022", fontsize=24)
ax.set_xlabel('Date', fontsize=16)
fig.autofmt_xdate()
ax.set_ylabel("Unemp Rate", fontsize=16)
ax.tick_params(labelsize=16)

plt.savefig('ohio_unemployment.png', bbox_inches='tight')
plt.show()