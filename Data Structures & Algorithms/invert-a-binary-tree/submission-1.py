# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def dfs(root):
            root.left,root.right = self.invertTree(root.right) if root.right else root.right ,self.invertTree(root.left)  if root.left else root.left
            return root    
        return   dfs(root) if  root else  None 
        