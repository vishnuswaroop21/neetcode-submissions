# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        carry = 0 
        summ = dummy = ListNode(0,None)
        while l1 and l2:
            tot = l1.val + l2.val + carry 
            temp =  ListNode(tot%10,None)
            carry = tot//10
            summ.next = temp 
            summ = temp 
            l1 = l1.next
            l2 = l2.next 
        while l1 :
            tot = l1.val + carry 
            temp =  ListNode(tot%10,None)
            carry = tot//10
            summ.next = temp 
            summ = temp 
            l1 = l1.next
        while l2 :
            tot = l2.val + carry 
            temp =  ListNode(tot%10,None)
            carry = tot//10
            summ.next = temp 
            summ = temp 
            l2= l2.next     
        while carry > 0 :
            temp =  ListNode(carry%10,None)
            carry = carry//10
            summ.next = temp 
            summ = temp 
        return dummy.next 