# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = ListNode(next=head)

        prev = dummy

        front = head

        for i in range(n):
            front = front.next

        
        while front:
            prev = prev.next
            front = front.next
        
        prev.next = prev.next.next

        return dummy.next