"""Replacement
Solved
Time Limit: 1 secMemory: 256 MB
Description
Given a number
N
N and an array
A
A of
N
N numbers. You need to replace every positive number in the array with
1
1, and every negative number with
2
2. Zeroes remain unchanged.
Print the array after the replacements.
Input Format
The first line contains an integer
T
T, the number of test cases.
For each test case:
The first line contains an integer
N
N, the number of elements.
The second line contains
N
N space-separated integers representing the array
A
A.
Output Format
Print the array after the replacements, with its values separated by spaces.
Constraints
1≤T≤10
1≤T≤10

2≤N≤103
2≤N≤10
3


−105≤Ai≤105
−10
5
≤A
i
​
≤10
5
Sample Input 1
1
5
1 -2 0 3 4
Sample Output 1
1 2 0 1 1
Note
In the first and only test case:
The original array is:
[1,−2,0,3,4]
[1,−2,0,3,4].
Replacing positive numbers with
1
1: positions
0
0,
3
3, and
4
4 become
1
1.
Replacing negative numbers with
2
2: position
1
1 becomes
2
2.
Zero remains unchanged at position
2
2.
The resulting array is
[1,2,0,1,1]
[1,2,0,1,1].
"""




def my_function(array):
    
    for index, value in enumerate(array):
        if value > 0 :
            array[index] = 1
        elif value < 0 :
            array[index] = 2
        else:
            array[index] = value 
            
    return array

if __name__ == "__main__":
    nums = [1,-2,0,3,4]
    result = my_function(nums)
    print(result)


