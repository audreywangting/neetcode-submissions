# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # traverse 2 list at the same time and add them 
        # create new linked list
        dummy = ListNode(0)
        curr = dummy
        curr_1 = l1
        curr_2 = l2
        carry = 0 # keep進位

        while curr_1 or curr_2 or carry:
            val_1 = curr_1.val if curr_1 else 0
            val_2 = curr_2.val if curr_2 else 0

            total = val_1 + val_2 + carry
            carry = total // 10 
            digit = total % 10

            curr.next = ListNode(digit)
            curr = curr.next

            if curr_1:
                curr_1 = curr_1.next 
            if curr_2:
                curr_2 = curr_2.next 
        
        return dummy.next






        