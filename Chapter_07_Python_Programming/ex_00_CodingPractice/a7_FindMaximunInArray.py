# Find and print the maximum element in an array of integers
arr=[10, 15, 8, 3]

#max_num = max(arr)
#print("Maximum number in the set is:", max_num)

max_val= arr[0]

for num in arr:
    if num>max_val:
        max_val=num

print("Maximum number in the set is:", max_val)