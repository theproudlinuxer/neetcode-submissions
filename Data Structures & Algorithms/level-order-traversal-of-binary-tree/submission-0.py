# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []
        level = 0

        q = deque([root])
        
        while len(q) > 0:
            level = []
            for i in range(len(q)):
                node = q.popleft()
                if node is None:
                    continue
                level.append(node.val)
                q.append(node.left)
                q.append(node.right)
            if level:
                result.append(level)
             
        return result
