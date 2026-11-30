#2 MaxProductOfThree
def solution(A):
    A.sort() #sorts the list from smallest to biggest
    max1 = A[len(A)-1] * A[len(A)-2] * A[len(A)-3] #gives the product of the last three numbers
    max2 = A[0] * A[1] * len(A)-1 #gives the product of the first 2 (might be negative) and the last
    return max(max1, max2) #returns the biggest value of both