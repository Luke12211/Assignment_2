def solution(A: list[int]) -> int:
    n = len (A) #Gets the total number of elements in the array

    A.sort() #Sorts A in ascending order so the smallest numbers are at the start and largest at the end

    top_three = A[n - 1] * A[n - 2] * A[n - 3] #Product of the three largest elements after sorting

    two_min_one_max = A[0] * A[1] * A[n - 1] #Product of the two smallest elements and the largest element

    if top_three > two_min_one_max:
        return top_three #Returns whichever product is greater

    return two_min_one_max

#Example:

A = [-3, 1, 2, -2, 5, 6]
print(solution(A))