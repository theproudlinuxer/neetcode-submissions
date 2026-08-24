# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, Next=None):
#         self.val = val
#         self.next = Next 

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        sumlist : ListNode = ListNode() # head is dummy
        sumiter : ListNode = sumlist # iterating var

        carry_bit = 0

        # until the final node
        while l1 is not None or l2 is not None or carry_bit!=0:

            v1 = l1.val if l1 is not None else 0
            v2 = l2.val if l2 is not None else 0

            sum = (v1 + v2 + carry_bit)
            sum_bit = sum % 10 # last dig

            temp = ListNode(
                val = sum_bit
            )
            # print(carry_bit, sum, temp.val)

            carry_bit = sum // 10 # carry over (calculating it late so previous carry gets added)

            sumiter.next = temp

            # next iteration
            sumiter = sumiter.next 
            if l1 is not None: l1 = l1.next
            if l2 is not None: l2 = l2.next

        return sumlist.next 
 