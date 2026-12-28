"""
Print "Lucky" (without quotes) if the frequency of the minimum element is odd, otherwise print "Unlucky" (without quotes).


"""

def my_function(elements,array):
    
    min_pos = 0
    count = 0
    
    for i in range(0, elements):
        print("i",i)
        if array[i] < array[min_pos]:
            min_pos = i
            print("min",min_pos)
            count = 0      
            print("count",count)
    
        if array[i] == array[min_pos]:
            count += 1      
            print("count",count)
    print("final count", count)
    if count % 2 == 0:
    
        print("Unlucky")
    
    else:
        print("Lucky")
            
   
    

if __name__ == "__main__":
    T = int(input())

    for i in range(T):
        elements = int(input())
        N = list(map(int, input().split()))
       
        my_function(elements, N)