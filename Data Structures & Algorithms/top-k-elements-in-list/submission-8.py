class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [[] for _ in range(len(nums) + 1)]
        count_map = {}
        res = []

        for n in nums:
            count_map[n] = count_map.get(n, 0) + 1

        for n, c in count_map.items():
            counts[c].append(n)

        for i in range(len(counts) - 1, 0, -1):
            for j in range(len(counts[i])):
                res.append(counts[i][j])
                if len(res) == k:
                    return res
