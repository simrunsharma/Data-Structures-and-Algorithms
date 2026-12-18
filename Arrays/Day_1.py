""" Question:
A hollow rectangle is a rectangle where the borders are filled with '*' and the interior is empty (spaces).
Input Format
The first line contains an integer
T
T denoting the number of test cases.
For each test case, there is a line containing two numbers
N
N and
M
M, the length and width of the rectangle.
Output Format
For each test case, print the pattern.
Constraints
1≤T≤100
1≤T≤100

2≤N,M≤200
2≤N,M≤200
Sample Input 1
1
2 2
Sample Output 1
**
**

Sample Input 2
2
4 4
4 4
Sample Output 2
****
*  *
*  *
****
****
*  *
*  *
****
Sample Input 3
1
4 5
Sample Output 3
*****
*   *
*   *
*****


"""



def my_function(n,m):
    """
    N = length
    M = width
    """

    print('*' * M)
    for i in range(0,(N//2)):
        print('*   *')
    print('*' * M)  
   

    

if __name__ == "__main__":
    N = 4
    M = 5
    result = my_function(n=N, m=M)
    
    