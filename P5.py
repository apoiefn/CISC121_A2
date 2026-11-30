#5 CountTriangles
def solution(A):
    A.sort() #sorts the list from smallest to biggest
    n = len(A) #assigns the length of the array
    triangle = 0 #set the number of triangles to 0
    for p in range(n-2):#n-2 keeps r in range
        r = p + 2 #assigns the position of r
        for q in range(p+1, n-1):
            while r < n and A[p] + A[q] > A[r]:
                r += 1 #increases r while our assumption is correct

            triangle += r - q - 1 #this gives the number of triangles all at once
    return triangle