class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x : x[0])
        curr = intervals[0]
        count = 0

        for i in range(1, len(intervals)):
            if curr[1] <= intervals[i][0]:
                curr = intervals[i]

            else:
                count += 1
                if curr[1] > intervals[i][1]:
                    curr = intervals[i]

        return count