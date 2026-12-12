# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode()

        l = dummy
        dummy.next = r = head

        for i in range(n):
            r = r.next
        
        while r:
            r = r.next
            l = l.next

        if l.next:
            temp = l.next.next
            l.next = temp

        return dummy.next

