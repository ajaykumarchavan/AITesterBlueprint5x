# You are given two lines of input, each containing a sorted (non-decreasing) list of space-separated integers. Merge the two arrays into a single sorted array and print it as space-separated integers on one line.

arr1=[1,3,5]
arr2=[2,4,6]

merged=arr1+arr2
merged.sort()
print(*merged)