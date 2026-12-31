"""
Problem: LC 435 - Non-overlapping Intervals
Link/Submitted in: https://leetcode.com/problems/non-overlapping-intervals/submissions/2228915784/
Pattern: Intervals (Greedy Sort by End Time)
Invariant: After sorting by end time, maintain prev_end as the end of the last kept interval; keeping the earliest-finishing interval leaves maximum room for all remaining intervals.
Time: O(n log n) | Space: O(n)
Gotcha: Sort by end time (interval[1]), not start time; use strict start < prev_end so touching intervals like [1, 2] and [2, 3] do not overlap, and leave prev_end unchanged when removing an overlapping interval.
"""

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        if not intervals:
            return 0

        ordered = sorted(intervals, key=lambda interval: interval[1])
        removed = 0
        prev_end = ordered[0][1]

        for start, end in ordered[1:]:
            if start < prev_end:
                removed += 1
            else:
                prev_end = end

        return removed
