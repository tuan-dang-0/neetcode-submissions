# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        

        # 1 2 3

        #

        # split in half

        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        list1, list2 = head, slow.next

        slow.next = None

        # reverse second half

        prev = None
        curr = list2
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        
        list2 = prev

        # merge

        dummy = ListNode()
        tail = dummy

        while list2:

            next1 = list1.next
            next2 = list2.next

            tail.next = list1
            tail.next.next = list2

            list1 = next1
            list2 = next2

            tail = tail.next.next
        
        tail.next = list1

