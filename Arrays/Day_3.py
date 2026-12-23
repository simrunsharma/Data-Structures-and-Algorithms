"""
Pyramid Pattern:

Description
Write a program to print a pyramid pattern of height N. See the sample examples.
Input Format
The first line contains the number of test cases, T.
A line containing an integer N, denoting the pyramid's height.
Output Format
For each test case, print the pyramid pattern of height N using '*' symbols.
Print the outputs for different test cases consecutively without any separator.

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
    
  