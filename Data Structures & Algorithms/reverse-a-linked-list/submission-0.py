# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # initial conditions to get to the next node, not the head
        curr = head
        prev : Optional[ListNode] = None
        next : Optional[ListNode] = None

        while curr is not None:
            # get the next element
            next = curr.next
            
            # reverse the link
            curr.next = prev

            # go to next element (not exactly curr.next, but just the next)
            prev = curr
            curr = next

        

        if curr is not None: print("curr", curr, prev, head)
        if prev is not None: print("prev", curr, prev, head)
        if head is not None: print("head", curr, prev, head)
        
        return prev
 