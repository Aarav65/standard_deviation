import csv
import math

# Read the CSV file
with open("student-por.csv", newline="") as f:
    re = csv.reader(f)
    data = list(re)

# Remove the header
data.pop(0)

print(type(data))
print(data)

# Extract G3 (Final Score)
new_data = []
for row in data:
    new_data.append(float(row[32]))   # G3 column

# Calculate Mean
n = len(new_data)

total = 0
for value in new_data:
    total += value

mean = total / n
print("Mean is", mean)

# Calculate Variance
squared_diff = []

for x in new_data:
    difference = x - mean
    squared_diff.append(difference ** 2)

variance = sum(squared_diff) / n

# Calculate Standard Deviation
standard_deviation = math.sqrt(variance)

print("Variance is", variance)
print("Standard Deviation is", standard_deviation)

# Interpretation
if standard_deviation < 5:
    print("Interpretation: Very consistent scores")
elif standard_deviation <= 10:
    print("Interpretation: Moderate variation")
else:
    print("Interpretation: High variation")

# Students scoring above the mean
count = 0
for score in new_data:
    if score > mean:
        count += 1

print("Students above Mean:", count)