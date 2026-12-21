class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        heap = []
        
        for l in range(len(points)):
            x, y = points[l]
            distance = (x) ** 2 + (y) ** 2
            heapq.heappush(heap, (-distance, [x, y]))
            if len(heap) == k + 1:
                heapq.heappop(heap)

        for item in heap:
            res.append(item[1])

        return res