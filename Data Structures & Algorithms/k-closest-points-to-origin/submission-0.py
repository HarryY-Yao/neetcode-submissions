class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        heap = []
        
        for l in range(len(points)):
            x, y = points[l]
            distance = (x) ** 2 + (y) ** 2
            heapq.heappush(heap, (distance, [x, y]))

        while len(res) < k and len(heap) > 0:
            res.append(heapq.heappop(heap)[1])

        return res