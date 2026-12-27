# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from heapq import heapify,heappush,heappop
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        number_of_list = len(lists)
        if lists == 0:
            return None

        dics = {i:v for i,v in enumerate(lists) if v != None}
        print(dics)
        if len(dics) == 0:
            return None
        print
        first = [(v.val ,i) for i,v in dics.items()]
        heapify(first)
        dummy = node =ListNode()
        while any(dics.values()):
            least_val,index = heappop(first)
            print(least_val,index)
            node.next = dics[index]
            node =node.next
            dics[index] = dics[index].next
            if dics[index]:
                heappush(first,(dics[index].val,index))
        return dummy.next



        
        