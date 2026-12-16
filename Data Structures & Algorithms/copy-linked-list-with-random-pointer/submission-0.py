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
        # use hashmap to keep the relationship
        # then traverse to get the nodes
        copy = {}

        # 1. hashmap
        curr = head
        while curr:
            copy[curr] = Node(curr.val)
            curr = curr.next

        # 2. traverse and copy next + random ptr
        curr = head
        while curr:
            copy[curr].next = copy.get(curr.next) # next
            copy[curr].random = copy.get(curr.random) # random
            curr = curr.next

        return copy.get(head)





        