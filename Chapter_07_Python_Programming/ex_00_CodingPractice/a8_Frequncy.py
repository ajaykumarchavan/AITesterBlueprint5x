# Find and print the frequency of each element in an array.
num=[5,5,3,3,3,1,2]

num_count={}
for item in num:
    if item in num_count:
        num_count[item]+=1
    else:
        num_count[item]=1

for number, count in num_count.items():
    print(f"{number} appears {count} times")

#Output: 5 appears 2 times
# 3 appears 3 times
# 1 appears 1 times
# 2 appears 1 times