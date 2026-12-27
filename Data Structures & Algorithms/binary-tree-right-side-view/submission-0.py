# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([root])
        res = []
        while q:
            leng = len(q)
            rightmost = None
            for _ in range(leng):
                temp =  q.popleft()
                if temp:
                    rightmost = temp.val
                    q.append(temp.left)
                    q.append(temp.right)
            if rightmost:
                res.append(rightmost)
        return res
            
