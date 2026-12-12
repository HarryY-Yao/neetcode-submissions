# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 and not list2:
            return list1

        if list2 and not list1:
            return list2
        
        if not list2 and not list1:
            return None

        curr1 = list1
        curr2 = list2

        if curr1.val < curr2.val:
            head = curr1
        else:
            head = curr2

        while curr1 and curr2:
            temp1 = curr1.next
            temp2 = curr2.next

            if curr1.val >= curr2.val:
                while temp2 and curr1.val >= temp2.val:
                    curr2 = temp2
                    temp2 = curr2.next
                curr2.next = curr1
                curr2 = temp2
            
            else:
                while temp1 and curr2.val > temp1.val:
                    curr1 = temp1
                    temp1 = curr1.next
                curr1.next = curr2
                curr1 = temp1

        return head



        