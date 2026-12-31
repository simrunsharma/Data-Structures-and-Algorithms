"""

Given K and S, count the ordered triples (X, Y, Z) of integers
with 0 ≤ X, Y, Z ≤ K and X + Y + Z = S.

Input: A single line with K and S.
Output: Print the number of such triples.



"""



def my_function(elements):
    
    a = 0
    b = 1

    for i in range(0,elements):
        print(a, end = " ")
        #python when assigning uses the old a and b so a = b means a = old b
        a,b = b, a+ b
    
    
    

if __name__ == "__main__":
    T = int(input())

    
    for i in range(T):
        #elements, M = map(int, input().split())
        #A = list(map(int, input().split()))
        elements = int(input())
        my_function(elements)