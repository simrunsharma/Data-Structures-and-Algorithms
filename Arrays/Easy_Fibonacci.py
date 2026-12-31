"""

Print the first N terms of the Fibonacci sequence, 
where fib(1) = 0, fib(2) = 1 and every later term is the sum of the two before it.

Input: A single integer N.
Output: Print the first N Fibonacci numbers separated by spaces.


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