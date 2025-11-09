#given list
scores = [65, 88, 42, 90, 73, 55]
#initialize counter
above_70_count = 0
below_or_equal_70_count = 0
#iterate through scores
for s in scores:
    if s > 70:
        above_70_count += 1
else:
    below_or_equal_70_count += 1
#results
print(f"Number of scores above 70: {above_70_count}")
print(f"Number of scores 70 or below: {below_or_equal_70_count}")        