num=[10, 15, 8, 3]

#max_num = max(num)
#print("Maximum number in the set is:", max_num)

max_val= num[0]

for i in num:
    if i>max_val:
        max_val=i

print("Maximum number in the set is:", max_val)