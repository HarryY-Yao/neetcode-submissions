class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        largest_container = 0

        while (l < r):
            length = r - l
            height = min(heights[l], heights[r])
            area = length * height

            largest_container = max(largest_container, area)

            if heights[l] >= heights[r]:
                r -= 1
            else:
                l += 1
        
        return largest_container