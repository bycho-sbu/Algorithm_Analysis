# Task #4-3
# Merging Two Binary Trees
# When given 2 binary trees, your goal is to merge them. The merging process follows with the rules below.

# When the nodes overlap from the 2 trees, you sum their corresponding node values.
# When first tree's node value is NULL and the second tree's node is present, you merge as the second tree's node value.

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None

class Solution:
     def mergeTrees(self, t1, t2):
        """
        :type t1: TreeNode
        :type t2: TreeNode
        :rtype: TreeNode
        """
        #Code Here
        # base case if both are null return null, if one of them is null return other and done as it is leaf

        # iterate left and right simultaneously

        if not t1 and not t2:
            return None
        
        if t1 and not t2:
            return t1
        
        if t2 and not t1:
            return t2
        
        merge_node = TreeNode(t1.val + t2.val)
        #recursive case
        merge_node.left = self.mergeTrees(t1.left, t2.left)
        merge_node.right = self.mergeTrees(t1.right, t2.right)

        return merge_node
        