""""
Selection Sort:

"""





def my_function(array):
    """ sorting using selection sort.
    The reason why we do length - 1 in the range because by the time you get to the second
    to last number in array the last element by default is sorted
    
    """

    length = len(array)

    for i in range(0,length-1):
        
        min_pos = i
        print("min_pos",min_pos)
        for j in range(i+1, length):
            print("j",j)
            if array[j] < array[min_pos]:
                min_pos = j
                print("min_pos in loop",min_pos)
        #swap time
        if min_pos != i:
            
            temp = array[i]
            print("temp", temp)
            array[i] = array[min_pos]
            array[min_pos] = temp


        
    print(array)

    return None

if __name__ == "__main__":
    nums = [6,5,3,2,1,4]
    result = my_function(nums)
    print(result)
    nums1 = [1,-2,0,3,4]
    result1 = my_function(nums1)
    print(result1)