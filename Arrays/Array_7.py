"""
Given a number N and two arrays A, B of N numbers. Determine if B is a permutation of A or not.
Note: A permutation is an arrangement of all or part of a set of objects.
For example: The arrays [2, 1, 3], [3, 2, 1], and [2, 3, 1] are permutations of the array [1, 2, 3].

Print "yes" if array B is a permutation of A, otherwise print "no" without quotations.


"""

def my_function(elements,A,B):
    
    my_dict = {}
    my_B_dict = {}
    for i in range(0,len(A)):
        if A[i] in my_dict:
            my_dict[A[i]] +=1
        else:
            my_dict[A[i]] = 1
    for i in range(0,len(B)):
        if B[i] in my_B_dict:
            my_B_dict[B[i]] +=1
        else:
            my_B_dict[B[i]] = 1        
    
    if my_dict == my_B_dict:
        print("yes")
    else:
        print("no")
    

if __name__ == "__main__":
    T = int(input())

    for i in range(T):
        elements = int(input())
        A = list(map(int, input().split()))
        B = list(map(int, input().split()))
        my_function(elements, A, B)