def my_function(n):
    """
    n = number of lines for the pyramid
    """
    start = '1'
    space = n -1 
    
    for i in range(0,n): 
        if i == 0:
            line = ' ' * (2*space)  + start 
            print(line)
            space -=1

        else:
            climb = i + 1
            start = start + ' ' + str(climb) 

            fall = ''
            line = ' ' * (2*space)  + start 
            for j in range(i,0,-1):
                print('fall',fall)
                fall = fall + ' ' + str(j)
            print(line+fall)
            space -=1
        
        
    

if __name__ == "__main__":
    T = int(input())

    for i in range(T):
        N = int(input())
        my_function(N)