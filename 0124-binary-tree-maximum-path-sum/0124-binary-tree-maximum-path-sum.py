# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        max_i = float("-inf")

        def dfs(root):
            nonlocal max_i
            if not root:
                return 0
            length_left = max(0, dfs(root.left))
            length_right = max(0, dfs(root.right))

            max_i = max(max_i, length_left + length_right + root.val)
            return root.val + max(length_left, length_right)
        dfs(root)
        return max_i
