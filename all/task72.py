# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #7-2 |   Posted on 11/04 Due 11/11   |
# |:--|:--:|--:|
# 
# 
# # Task #7-2
# 
# ## Permutation
# 
# Given a collection of <strong>distinct</strong> integers, return all possible permutations.
# 
# 
# ### Example 1:
# > **Input**:  [1,2,3]<br>
# > **Output**: <br> 
# [ <br>
#   [1,2,3],<br>
#   [1,3,2],<br>
#   [2,1,3],<br>
#   [2,3,1],<br>
#   [3,1,2],<br>
#   [3,2,1]<br>
# ]<br>

# %% [markdown]
# #### Write your algorithm here:

# %%
from typing import List  
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(start: int):

            if start == len(nums):
                res.append(nums[:])
                return
            for curr in range(start,len(nums)):
                nums[start], nums[curr] = nums[curr], nums[start]
                backtrack(start + 1)
                nums[start], nums[curr] = nums[curr], nums[start]

        backtrack(0)
        return res

       

# %% [markdown]
# #### Test your code freely:

# %%
tester = Solution() 
tester.permute([1,2,3])
tester.permute([4,3,2,1])

# %% [markdown]
# #### Try the algorithm with test cases:

# %%
import time

start_time = time.time()
assert (tester.permute([1]) == [[1]])
assert (tester.permute([1,2]) == [[1,2],[2,1]])
#assert (tester.permute([1,2,3]) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
assert (tester.permute([1,2,3]) == [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 2, 1], [3, 1, 2]])
#assert (tester.permute([4,3,2,1]) == [[4, 3, 2, 1],[4, 3, 1, 2], [4, 2, 3, 1], [4, 2, 1, 3], [4, 1, 3, 2] ,[4, 1, 2, 3] ,[3, 4, 2, 1] ,[3, 4, 1, 2] ,[3, 2, 4, 1], [3, 2, 1, 4], [3, 1, 4, 2] ,[3, 1, 2, 4], [2, 4, 3, 1],[2, 4, 1, 3] ,[2, 3, 4, 1],[2, 3, 1, 4],[2, 1, 4, 3],[2, 1, 3, 4], [1, 4, 3, 2],[1, 4, 2, 3],[1, 3, 4, 2], [1, 3, 2, 4],[1, 2, 4, 3],[1, 2, 3, 4]])
assert (tester.permute([4,3,2,1]) == [[4, 3, 2, 1],[4, 3, 1, 2], [4, 2, 3, 1], [4, 2, 1, 3], [4, 1, 2, 3], [4, 1, 3, 2], [3, 4, 2, 1], [3, 4, 1, 2], [3, 2, 4, 1], [3, 2, 1, 4], [3, 1, 2, 4], [3, 1, 4, 2], [2, 3, 4, 1], [2, 3, 1, 4], [2, 4, 3, 1], [2, 4, 1, 3], [2, 1, 4, 3], [2, 1, 3, 4], [1, 3, 2, 4], [1, 3, 4, 2], [1, 2, 3, 4], [1, 2, 4, 3], [1, 4, 2, 3], [1, 4, 3, 2]])

print("%s seconds" % (time.time() - start_time))


