import time
from random import randint, shuffle
# The set s orginially contains numbers from 1 to n. 
# But unfortunately, due to the data error, one of the numbers 
# in the set got duplicated to another number in the set, which results 
# in repetition of one number and loss of another number.
# Given an array nums representing the data status of this set after 
# the error. Your task is to firstly find the number occurs twice 
# and then find the number that is missing. Return them in the form 
# of an array.

# The given array size len(nums) will in the range [2, 10000].
# The given array's numbers won't have any order.
# Make sure it handles the case where 1 < len(nums) < 10001 
# by raising a ValueError.
# Make sure it can also handle the case where the maximum value x
# in nums is larger than the given array size by rasing an exception (ValueError or IndexError).

# Input: nums = [1, 2, 2, 4]
# Output: (2, 3)
# Input: nums = [1, 3, 2, 9, 8, 7, 6, 5, 4, 3]
# Output: (3, 10)
# Input: nums = [1, 2, 3]
# Output: (0, 0)

def findErrorNums(nums):
    twice=0
    never=0
    minNum = min(nums)
    maxNum = max(nums)
    ### BEGIN SOLUTION
    # value error 1 < len(nums) < 10001 
    if not (1 < len(nums) < 10001):
        raise ValueError("The array size must be in the range [2,10000]")
    
    # index error
    if(maxNum > len(nums)):
        raise ValueError("The maximum value x in nums is larger than the given array")

    nums.sort()
    print(nums)
    j =0
    for i in range(minNum,maxNum+1):
        # it is missing the last number
        if (i != nums[j]):
            twice = nums[j]
            if(maxNum != len(nums)):
                never = maxNum +1
                break
            else:
                never = i
        j= j+1
    ### END SOLUTION
    return twice, never
def main():
    #print(findErrorNums([1, 2, 2, 4]))
    #print(findErrorNums([1, 3, 2, 9, 8, 7, 6, 5, 4, 3]))
    print(findErrorNums([1, 2, 3]))

if __name__ == "__main__":
    main()