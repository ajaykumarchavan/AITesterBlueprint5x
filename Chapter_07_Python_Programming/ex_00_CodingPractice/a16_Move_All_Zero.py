# Given an array of integers on one line, move all zeros to the end of the array while keeping the relative order of the non-zero elements unchanged. Print the resulting array space-separated.

arr=[0, 1, 0, 3, 12]

def move_zeros_to_end(arr):
    non_zero_index = 0

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[non_zero_index] = arr[i]
            non_zero_index += 1

    while non_zero_index < len(arr):
        arr[non_zero_index] = 0
        non_zero_index += 1
        

move_zeros_to_end(arr)
print(*arr)