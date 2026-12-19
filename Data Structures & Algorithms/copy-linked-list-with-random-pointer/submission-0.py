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

        mapper = {None : None}

        curr = head

        while curr:

            if curr not in mapper:
                copy = Node(x=curr.val)
                mapper[curr] = copy
            
            if curr.next and curr.next not in mapper:
                nextCopy = Node(x=curr.next.val)
                mapper[curr.next] = nextCopy
            
            if curr.random and curr.random not in mapper:
                randomCopy = Node(x=curr.random.val)
                mapper[curr.random] = randomCopy

            copy = mapper[curr]
            copy.next = mapper[curr.next]
            copy.random = mapper[curr.random]
            curr = curr.next
        
        return mapper[head]

            