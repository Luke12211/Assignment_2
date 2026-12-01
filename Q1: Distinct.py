def solution(A: list[int]) -> int:
    #Gets the total number of elements in the array
    n = len(A)

    #if the array is empty, there are 0 distinct values
    if n ==0:
        return 0

    #Sort A into ascending order so identical values sit next to each other
    A.sort()

    #Because n > 0, the first element counts as 1 distinct value
    distinct_count = 1

    #Compare each element starting from index 1 with the one right of it
    for i in range (1, n):
        if A[i] != A[i - 1]:
            distinct_count += 1

    return distinct_count #returns the total count of unique values

#Example:
A = [2, 1, 1, 2, 3, 1]
print(solution(A))