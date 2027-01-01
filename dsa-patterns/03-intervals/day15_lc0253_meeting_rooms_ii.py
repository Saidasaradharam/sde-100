"""
Problem: LC 253 - Meeting Rooms II
Link/Submitted in: https://neetcode.io/problems/meeting-schedule-ii/history?list=neetcode150&submissionIndex=0
Pattern: Intervals + Min-Heap (Chronological Sweep)
Invariant: After sorting by (start, end), end_times holds the end time of every allocated room; each iteration either reuses the earliest-ending room (end_times[0] <= start) via heapreplace or allocates a new one, so len(end_times) never shrinks and equals the peak concurrent rooms.
Time: O(n log n) | Space: O(n)
Gotcha: Use <= (not <) in end_times[0] <= start so back-to-back meetings like [0, 10] and [10, 20] reuse one room; break start-time ties by end time so zero-length meetings like [5, 5] release before [5, 10] starts.
"""

import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        ordered = sorted(intervals, key=lambda interval: (interval.start, interval.end))
        end_times: list[int] = []

        for interval in ordered:
            if end_times and end_times[0] <= interval.start:
                heapq.heapreplace(end_times, interval.end)
            else:
                heapq.heappush(end_times, interval.end)

        return len(end_times)
