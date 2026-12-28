"""
First, find the minimum and maximum numbers in the array [4, 1, 3, 10, 8], which are 1 and 10 respectively. By swapping these two numbers, the array becomes [4, 10, 3, 1, 8].

"""

def my_function(elements,array):
    
    min_pos = 0
    max_pos = 0
    
    for i in range(0, elements):
        
        if array[i] < array[min_pos]:
            min_pos = i
        if array[i] > array[max_pos]:
            max_pos = i
        
            
    #swapping now that I have max and min:
    temp = array[min_pos]
    array[min_pos] = array[max_pos]
    array[max_pos] = temp 
    return array
    

if __name__ == "__main__":
    T = int(input())

    for i in range(T):
        elements = int(input())
        N = list(map(int, input().split()))
       
        print(*my_function(elements, N))