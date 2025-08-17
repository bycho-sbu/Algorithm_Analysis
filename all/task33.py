# Task #3-3
# 132 Pattern
# Given an array of n integers nums, a 132 pattern is a subsequence of three integers nums[i], nums[j] and nums[k] such that i < j < k and nums[i] < nums[k] < nums[j].

# Return true if there is a 132 pattern in nums, otherwise return false.

# Example 1
# Input: nums = [1,2,3,4]

# Output: false

# Explanation: There is no 132 pattern in the sequence.

# Example 2
# Input: nums = [3,1,4,2]
# Output: true
# Explanation: There is a 132 pattern in the sequence: [1, 4, 2].
# Example 3
# Input: nums = [-1,3,2,0]
# Output: true
# Explanation: There are three 132 patterns in the sequence: [-1, 3, 2], [-1, 3, 0] and [-1, 2, 0].
# Constraints 
# n == nums.length
# 1 <= n <= 3 * 104
# -10^9 <= nums[i] <= 10^9

def find132pattern(self, nums):
    
    #CODE HERE
    # constraints
    if not(1 <= len(nums) <= 3 * 104):
        return False
    for num in nums:
        if not(-10**9 <= num <= 10**9):
            raise ValueError("elements in invalid range.")

    second = -10**9
    stack = []
    # iterate from the back
    for i in range(len(nums)-1,-1,-1):
        # a value smaller than second
        if(nums[i] < second):
            return True
        while stack:
            # this is second and nums[i] become 3rd
            if(stack[-1] > nums[i]):
                second = stack.pop()
        #first second value
        stack.append(nums[i])
    return False
    
    #return a boolean