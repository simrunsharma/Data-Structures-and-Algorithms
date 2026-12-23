"""
Description
Using characters: . (dot) and * (asterisk) print a grid-like pattern as shown in the sample test case.
Input Format
The first line of the input contains one integer T - the number of test cases. Then T test cases follow.
The first line of each test case contains two space-separated integers N, M.
Output Format
For each test case, print the required pattern.
Constraints
1 ≤ T ≤ 104
1 ≤ N, M ≤ 1000
It is guaranteed that the sum of N × M over all test cases does not exceed 106.

"""

def my_function(n):
    """
    n = number of lines for the pyramid
    """
    star = 1
    space = n -1 
    for i in range(0,n): 
        #print('space',space)
        print(' ' * (2*space) + '* ' * star)
        star = star + 2
        space -=1

    

if __name__ == "__main__":
    T = int(input())

    for i in range(T):
        N = int(input())
        my_function(N)