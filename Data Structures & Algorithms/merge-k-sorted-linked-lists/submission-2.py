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
            if lists[i]:
                curr = lists[i]
                heapq.heappush(heap, (curr.val, i, curr))

        curr = dummy
        while heap:
            val, i, node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next
            if node.next:
                node = node.next
                heapq.heappush(heap, (node.val, i, node))

        return dummy.next