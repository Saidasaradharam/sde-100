"""
Problem: LC 56 - Merge Intervals
Link/Submitted in: https://neetcode.io/problems/merge-intervals/history?list=neetcode150&submissionIndex=0
Pattern: Intervals (Sort by Start + Linear Sweep)
Invariant: After sorting by start time, every remaining interval has start >= merged[-1][0], so it can only overlap the last interval in merged; after each iteration, merged contains all processed intervals collapsed into disjoint ranges sorted by start.
Time: O(n log n) | Space: O(n) (sorted copy + output; O(n) Timsort buffer either way)
Gotcha: Use `start <= merged[-1][1]` (inclusive) so touching intervals like [1, 4] and [4, 5] merge; update the end with `max(merged[-1][1], end)` instead of overwriting it blindly so nested intervals like [1, 4] and [2, 3] do not shrink the range; copy `[ordered[0][0], ordered[0][1]]` so updating `merged[-1][1]` does not mutate the caller's input list.
"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if not intervals:
            return []

        ordered = sorted(intervals, key=lambda interval: interval[0])
        merged: list[list[int]] = [[ordered[0][0], ordered[0][1]]]

        for start, end in ordered[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])

        return merged


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
        ([[1, 4], [4, 5]], [[1, 5]]),
        ([[1, 4], [0, 4]], [[0, 4]]),
        ([[1, 4], [2, 3]], [[1, 4]]),
        ([[1, 10], [2, 4], [3, 8]], [[1, 10]]),
        ([[5, 9]], [[5, 9]]),
        ([], []),
        ([[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]], [[1, 10]]),
        ([[0, 0], [4, 4]], [[0, 0], [4, 4]]),
        ([[0, 0], [0, 0]], [[0, 0]]),
        ([[1, 4], [0, 2], [3, 5]], [[0, 5]]),
        ([[1, 4], [0, 0]], [[0, 0], [1, 4]]),
    ]
    for intervals, expected in test_cases:
        actual = sol.merge(intervals)
        assert actual == expected, (
            f"Failed for {intervals}: expected {expected}, got {actual}"
        )

    original = [[1, 4], [0, 2], [3, 5]]
    assert sol.merge(original) == [[0, 5]]
    assert original == [[1, 4], [0, 2], [3, 5]], "Input list was mutated"
    print(f"All {len(test_cases)} test cases + non-mutation check passed.")
