"""
For each value and index in the array print the index and value that is
less than or equal 10. In the format A[i] = value.

"""

def my_function(elements,array):
    
    for i, value in enumerate(array):

        if array[i] <= 10:
            print("A[" + str(i) + "] = " + str(value))
            

    return None
        
        
    

if __name__ == "__main__":
    T = int(input())

    for i in range(T):
        elements = int(input())
        N = list(map(int, input().split()))
        my_function(elements, N)