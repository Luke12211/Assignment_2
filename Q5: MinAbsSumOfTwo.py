def solution(A: list[int]) -> int:
    A_sorted = sorted(A) #Sort the array in ascending order so larger values are on the right and smaller ones are on the left

    left = 0
    right = len(A_sorted) - 1 #Start one pointer at the smallest element and one at the largest element

    minimum = float("inf") #Tracks the smallest absolute sum seen so far

    while left <= right: #loop while pointers haven't crossed
        current_sum = A_sorted[left] + A_sorted[right]
        abs_sum = abs(current_sum) #Compute the sum and its absolute value for the current pair

        if abs_sum < minimum:
            minimum = abs_sum #Updates minimum if we found a sum closer to 0

        if current_sum < 0:
            left += 1 #if sum is negative, move left to increase sum toward 0
        else:
            right -= 1 #otherwise, move right
    return minimum

#example
A = [1, 4, -3]
print(solution(A))

