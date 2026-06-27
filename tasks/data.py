# Q12
# Mobile Data Usage*
# A user has a 2GB/day data plan for 28 days.

# Task:

# * Calculate total data available in the month
# * If the user consumes 1.5GB daily, calculate remaining data at the end

data_plan =2

days =28

daily_data_usage =1.5

total_data = data_plan * days

reamining_data = total_data - (daily_data_usage * days)

print("Total data available in the month:", total_data, "GB")
print("Remaining data at the end of the month:", reamining_data, "GB")


