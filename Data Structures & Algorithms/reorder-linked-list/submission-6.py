# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        dummy = ListNode()

        if head.next is None:
            return

        l1 = l2 = temp = head
        prev = None

        while temp and temp.next:
            prev = l2
            l2 = l2.next
            temp = temp.next.next

        prev.next = None
        l2 = self.reverseList(l2)

        curr = dummy
        while l1 and l2:
            curr.next = l1
            l1 = l1.next
            curr = curr.next

            curr.next = l2
            l2 = l2.next
            curr = curr.next
        
        while l1:
            curr.next = l1
            l1 = l1.next
            curr = curr.next

        while l2:
            curr.next = l2
            l2 = l2.next
            curr = curr.next



    def reverseList(self, head):
        if head is None:
            return head

        curr = head
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev

        