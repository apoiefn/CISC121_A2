#4 AbsDistinct
def solution(A):
    #gives the length of the distinct values of the absolute values
    return len(set(abs(x) for x in A))