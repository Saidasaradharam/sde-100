"""
Problem: LC 11 - Container With Most Water
Link/Submitted in: https://neetcode.io/problems/max-water-container/history?list=allNC&submissionIndex=2
Pattern: Two Pointers (Opposite Ends, Greedy Shrink)
Invariant: Area is bounded by min(heights[start], heights[end]) and width (end - start); moving the taller wall can only shrink width without raising the bottleneck, so always move the shorter wall inward.
Time: O(n) | Space: O(1)
Gotcha: Always advance the pointer with the shorter height (when equal, moving either side is valid because any better container must lie strictly inside both walls).
"""

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        start, end = 0, len(heights) - 1
        while start < end:
            minHeight = min(heights[start], heights[end])
            currArea = (end - start) * minHeight
            maxArea = max (currArea, maxArea)
            if minHeight == heights[start]: start += 1
            else: end -= 1
        return maxArea