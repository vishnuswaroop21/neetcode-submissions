"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        randp  = ()
        listp = {None:None}
        node = head 
        newNode = dummy =   Node (x =0,next = None, random = None)

        while node:
            temp = Node (x =node.val,next =  None , random = node.random)
            listp[node] = temp 
            newNode.next =  temp
            newNode = newNode.next
            node =  node.next
        node = dummy.next

        while node:
            node.random =  listp[node.random]
            node = node.next

        return dummy.next
            

        