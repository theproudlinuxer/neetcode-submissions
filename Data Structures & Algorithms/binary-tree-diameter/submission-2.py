# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.d = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def dfs(root: Optional[TreeNode]):
            if root is None:
                return 0
            l = dfs(root.left)
            r = dfs(root.right)
            # this is the key calculation
            # it checks for the diameter, l+r or d, keeps updating
            # should cover most cases
            self.d = max(self.d, l+r)
            
            # oh this just returns height
            return 1 + max(l,r)

        dfs(root)
        return self.d