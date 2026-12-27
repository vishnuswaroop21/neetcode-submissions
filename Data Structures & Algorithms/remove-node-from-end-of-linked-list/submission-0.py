# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        leng = 0 
        le = head
        while le:
            leng+=1 
            le = le.next
        print (leng)
        trav = head 
        if leng-n == 0:
            return trav.next
        while leng-n-1 > 0:
            print('T',end=',')
            trav = trav.next
            leng-=1
        print('')
        trav.next = trav.next.next

        return head 
        