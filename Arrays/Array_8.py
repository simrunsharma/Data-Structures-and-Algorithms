"""
Given 2 numbers N, M and an array A of N numbers.
For every number from 1 to M, print how many times this number appears in this array.

Print M lines, the ith line should contain number of times that the number i appears in A.

"""

def my_function(elements,M,A):
    
    my_dict = {}
    
    for i in range(0,len(A)):
        my_dict[A[i]] = my_dict.get(A[i],0) + 1
    #print(my_dict)
    #checking to see 1 to M are in dict then print:
    for value in range (1,M+1):
        final = my_dict.get(value,0)
        print(final)
    
    

if __name__ == "__main__":
    T = int(input())

    
    for i in range(T):
        elements, M = map(int, input().split())
        A = list(map(int, input().split()))
        my_function(elements, M,A)