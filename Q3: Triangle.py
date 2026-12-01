def solution(A: list[int]) -> int:
    n = len(A) #Gets the total number of elements in the array

    if n < 3:
        return 0 #A triplet needs at least 3 elements

    A.sort() #Sorts A in ascending order so elements are non-decreasing

    for i in range(n - 2):
        if A[i] >=0 and A[i] + A[i + 1] > A[i + 2]:
            return 1 #checks each adjacent triplet, ensures all three sides are non-negative, and checks A[1] + A[i + 1] + A[i + 2]

    return 0 #returns 0 if no triangular triplet exists

#Example:

A = [10, 2, 5, 1, 8, 20]
print(solution(A))
