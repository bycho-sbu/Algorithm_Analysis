# %% [markdown]
# |  CSE373 Analysis of Algorithm  |  Programming Practice #5-1 |  Posted on 10/23 Due 10/30   |
# |:--|:--:|--:|
# 
# 
# # Task #5-3
# 
# ##  Binary Tree Level Order Traversal 
# 
# Given a binary tree, return the bottom-up level order traversal of its nodes' values. (ie, from left to right, level by level from leaf to root).
# 
# For example:
# Given binary tree [3,9,20,null,null,15,7],
# 
# **Example 1:**
# 
# **INPUT:**  
# 
# 
# 
# &emsp; Tree 1<br>
# 
# &emsp;&emsp;&emsp; 3 <br> 
# &emsp;&emsp;&emsp; / \ <br>
# &emsp;&emsp; 9 &emsp;  20 <br>
# &ensp; &ensp; &ensp;&ensp; &ensp; &ensp;/ &ensp;\ <br>
# &ensp; &ensp; &ensp; &ensp;&ensp;15 &ensp;7<br>
# 
# <br>
# 
# **OUTPUT:**
# return its bottom-up level order traversal as:
# [
#   [15,7],
#   [9,20],
#   [3]
# ]

# %%


# %%
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None


# %%


# %%
import collections

class Solution(object):
    def levelOrderBottom(self, root):
        """
        :type root: TreeNode
        :rtype: List[List[int]]
        """
        # append level by level
        # then insert that level 
        # use bfs traversal

        queue = collections.deque([root])
        res = []
        while queue:
            level = []
            for _ in range(len(queue)):
                curr = queue.popleft()
                level.append(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            res.insert(0,level)
        return res
        



# %% [markdown]
# #### Test your code freely:

# %%
#Example Test Trees
test_tree_root = TreeNode(3)
test_tree_root.left = TreeNode(9)
test_tree_root.right = TreeNode(20)
test_tree_root.right.left = TreeNode(15)
test_tree_root.right.right =TreeNode(7)

test_tree_2_root =TreeNode(1)
test_tree_2_root.left =TreeNode(2)
test_tree_2_root.right =TreeNode(3)
test_tree_2_root.left.right =TreeNode(4)
test_tree_2_root.right.right =TreeNode(5)

test_tree_2_root =TreeNode(1)
test_tree_2_root.left =TreeNode(2)
test_tree_2_root.right =TreeNode(3)
test_tree_2_root.left.right =TreeNode(4)
test_tree_2_root.right.right =TreeNode(5)

test_tree_3_root =TreeNode(0)

test_tree_4_root =TreeNode(1)
test_tree_4_root.left =TreeNode(2)
test_tree_4_root.left.left =TreeNode(3)
test_tree_4_root.left.left.left =TreeNode(4)
test_tree_4_root.left.left.left.left =TreeNode(5)

test_tree_5_root =TreeNode(1)
test_tree_5_root.left =TreeNode(2)
test_tree_5_root.left.right =TreeNode(3)
test_tree_5_root.left.right.left =TreeNode(4)
test_tree_5_root.left.left =TreeNode(5)

tester = Solution() 

print(tester.levelOrderBottom(test_tree_root)) 
print(tester.levelOrderBottom(test_tree_2_root)) 
print(tester.levelOrderBottom(test_tree_3_root)) 
print(tester.levelOrderBottom(test_tree_4_root)) 
print(tester.levelOrderBottom(test_tree_5_root)) 
 
#Should print : [ [15,7], [9,20], [3] ]
#Should print : [ [4,5], [2,3], [1] ]
#Should print : [ [0]]
#Should print : [[5], [4], [3], [2], [1]]
#Should print : [[4], [5, 3], [2], [1]]


# %%


# %% [markdown]
# **Try with Test Cases**

# %%
assert(tester.levelOrderBottom(test_tree_root) == [[15, 7], [9, 20], [3]])
assert(tester.levelOrderBottom(test_tree_2_root) == [[4, 5], [2, 3], [1]])
assert(tester.levelOrderBottom(test_tree_3_root) == [[0]])
assert(tester.levelOrderBottom(test_tree_4_root) == [[5], [4], [3], [2], [1]])
assert(tester.levelOrderBottom(test_tree_5_root) == [[4], [5, 3], [2], [1]])




