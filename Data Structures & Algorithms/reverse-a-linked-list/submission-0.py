# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # draw this out on paper to properly understand
        curr = head
        prev = None
        if (curr == None):
            return

        while (curr != None): 
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        
        return prev


        