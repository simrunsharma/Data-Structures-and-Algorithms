"""Description
Given a number
N
N and an array
A
A of
N
N numbers. Print the array in a reversed order.
Note:
Don't use built-in-functions.
Input Format
The first line contains
T
T, the number of test cases.
For each test case:
The first line contains
N
N, the number of elements.
The second line contains
N
N space-separated integers denoting the array.
Output Format
Print the array in a reversed order.
Constraints
1≤T≤10
1≤T≤10

1≤N≤1000
1≤N≤1000

0≤Ai≤109
0≤A
i
​
≤10
9
Sample Input 1
1
4
5 1 3 2
Sample Output 1
2 3 1 5
Sample Input 2
1
5
1 2 3 4 5
Sample Output 2
5 4 3 2 1
Note
Sample Input 1:
The original array is: [5, 1, 3, 2].
After reversing, the array becomes: [2, 3, 1, 5], which is printed as output.
Sample Input 2:
The original array is: [1, 2, 3, 4, 5].
After reversing, the array becomes: [5, 4, 3, 2, 1], which is printed as output.

"""


def my_function(array):
    """ Starting from the very last  value to the zero index, going backwards"""
    leftptr = 0
    reversed_array = [0] * len(array)
    for i in range(len(array) - 1, -1, -1):
        reversed_array[leftptr] = array[i]
        # print("leftptr", leftptr)
        # print("rev array:", reversed_array)
        leftptr += 1
        


    return reversed_array

if __name__ == "__main__":
    nums = [1,-2,0,3,4]
    result = my_function(nums)
    print(result)
    nums1 = [5,1,3,2]
    result1 = my_function(nums1)
    print(result1)