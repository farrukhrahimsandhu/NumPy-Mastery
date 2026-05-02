# Capstone Challenge: Create a 1D array of 1,000 dates starting from today (simulating Time Series data for Week 20).

import numpy as np

# 1. Get today's date
# 'D' ensures we are working with Days, not seconds or years
today = np.datetime64('today', 'D')

# 2. Generate 1,000 consecutive dates
# np.arange(start, stop, step) works with dates too!
# We just add 1000 to the start date to define the stop
dates = np.arange(today, today+1000)

print("Start Date:", dates[0])
print("End Date:  ", dates[-1])
print("\nFirst 5 Dates:\n", dates[:5])
print("\nLast 5 Dates:\n", dates[-5:])

