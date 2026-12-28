# Find and print all duplicate elements in an array.

items = [1, 2, 3, 2, 4, 1]
seen = set()
duplicates = set() # Use a set so each duplicate is recorded only once

for item in items:
    if item in seen:
        duplicates.add(item)
    else:
        seen.add(item)

print(list(duplicates))
#print(*duplicates)  # Unpack the set to print elements without brackets
