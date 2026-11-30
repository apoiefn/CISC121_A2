#3 Triangle
def solution(A):
    A.sort() #sorts the list from smallest to biggest
    n = len(A)
    if n < 3: #makes sure that the array is big enough
        return 0
    for i in range(n-2):#n-2 keeps A[i+2] in range
        if A[i] + A[i+1] > A[i+2]:#checks for triangle from smallest values to biggest
            return 1 #returns as soon as one is found
    return 0