# Task #2-3
# Build an Array With Stack Operations
# Given an array target and an integer n. In each iteration, you will read a number from list = {1,2,3..., n}.
# Build the target array using the following operations:
# Push: Read a new element from the beginning list, and push it in the array.
# Pop: delete the last element of the array.
# If the target array is already built, stop reading more elements.
# You are guaranteed that the target array is strictly increasing, only containing numbers between 1 to n inclusive.
# Return the operations to build the target array.
# You are guaranteed that the answer is unique.
# Example 1:
# Input: target = [1,3], n = 3 Output: ["Push","Push","Pop","Push"] Explanation: Read number 1 
# and automatically push in the array -> [1] Read number 2 and automatically push in the array then Pop it -> [1] 
# Read number 3 and automatically push in the array -> [1,3]
# Example 2:
# Input: target = [1,2,3], n = 3 Output: ["Push","Push","Push"]

# Example 3:
# Input: target = [1,2], n = 4 Output: ["Push","Push"] Explanation: You only need to read the first 2 numbers and stop.

# Example 4:
# Input: target = [2,3,4], n = 4 Output: ["Push","Pop","Push","Push","Push"]

# Constraints:
# 1 <= target.length <= 100
# 1 <= target[i] <= 100
# 1 <= n <= 100
# target is strictly increasing.
# *Rephrasing the question
# We want to recreate the array, target, and to do this, we must iterate over the list [1,2,3,...,n], 
# and at each value, we MUST push that value onto the array we're building. If it's a value we don't 
# want in our final array, then we must pop it from the array we're building.
# For example, if we're building target=[1,4,5] and n = 7,we're iterating through the list of [1,2,3,4,5,6,7]. 
# We first push the 1, then we push 2 and pop it since we don't want it, then push 3 and pop it since we don't 
# want it, push 4 and keep it since we want it, push 5 and keep it since we want it. We can stop iterating 
# through [1,2,3,4,5,6,7] since we have built [1,4,5]. Your output array should denote the push's and pop's 
# in text you did, i.e, you did a push op, you append 'Push' to your answer. So in this case, the output is 
# ['Push', 'Push', 'Pop', 'Push', 'Pop', 'Push', 'Push'].


"""
create new array for the output
iterate the array from 1 to n
and for each value in the target array if the i matches with the value in the target perform pop
else push
"""
def buildArray(self,target, n):
    operations = []
    target_set = set(target)  

    for num in range(1, n + 1):
        operations.append("Push")  
        if num not in target_set:
            operations.append("Pop")  
        elif num == target[-1]:  
            break

    return operations
