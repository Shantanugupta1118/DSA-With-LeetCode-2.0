# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxDiameter = 0
        def height(node):
            nonlocal maxDiameter
            if not node:
                return 0
            
            ln = height(node.left)
            rn = height(node.right)
            maxDiameter = max(maxDiameter, ln+rn)
            return max(ln, rn)+1

        height(root)
        return maxDiameter