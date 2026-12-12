# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        dummy = ListNode()

        for i in range(len(lists)):
            curr = lists[i]
            while curr:
                heapq.heappush(heap, curr.val)
                curr = curr.next

        curr = dummy
        for i in range(len(heap)):
            curr.next = ListNode(heapq.heappop(heap))
            curr = curr.next

        return dummy.next