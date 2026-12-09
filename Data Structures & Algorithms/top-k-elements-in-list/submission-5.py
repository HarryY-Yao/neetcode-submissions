class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [[] for _ in range(len(nums) + 1)]
        count_map = defaultdict(int)
        res = []

        for n in nums:
            count_map[n] += 1

        for n in count_map.keys():
            counts[count_map[n]].append(n)

        for i in range(len(counts) - 1, 0, -1):
            for j in range(len(counts[i])):
                if len(res) == k:
                    return res
                res.append(counts[i][j])

        return res
