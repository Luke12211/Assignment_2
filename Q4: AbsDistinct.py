def solution(A: list[int]) -> int:
    n = len(A) #Gets the total number of elements in the aray

    left = 0
    right = n - 1 #Start pointers at both ends of the sorted array

    distinct_count = 0 #tracks the number of distinct absolute values found so far
    current_abs = 0
    while left <= right: #Take the largest remaining absolute values from either end, processes elements until the two pointers cross
        left_abs = abs(A[left])
        right_abs = abs(A[right])

        if left_abs > right_abs:
            current_abs = left_abs
        elif right_abs > left_abs:
            current_abs = right_abs
        else:
            current_abs = left_abs
    #Counts this absolute value once
        distinct_count += 1

        while left <= right and abs(A[left]) == current_abs:
            left += 1 #moves left pointer past any remaining elements with this absolute value
        while left <= right and abs(A[right]) == current_abs:
            right -= 1 #moves right pointer past any remaining elements with this absolute value

    return distinct_count #returns the total count of distinct absolute values

#Example
A = [-5, -3, -1, 0, 3, 6]

print(solution(A))