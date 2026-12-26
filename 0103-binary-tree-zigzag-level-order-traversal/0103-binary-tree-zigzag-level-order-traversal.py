# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        queue = deque([root])
        result: list[list[int]] = []
        leftToRight = True

        while queue:
            levelSize = len(queue)
            level = deque()

            for _ in range(levelSize):
                node = queue.popleft()
                if leftToRight:
                    level.append(node.val)
                else:
                    level.appendleft(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(list(level))
            leftToRight = not leftToRight
        return result