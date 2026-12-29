"""
Problem: LC 57 - Insert Interval
Link/Submitted in: https://neetcode.io/problems/insert-new-interval/history?list=allNC&submissionIndex=0
Pattern: Intervals (Three-Phase Linear Sweep, No Sort)
Invariant: Input intervals are sorted and disjoint. Phase 1 appends every interval ending strictly before new_start; Phase 2 absorbs every interval starting at or before new_end into [new_start, new_end] before emitting it; Phase 3 appends the remaining non-overlapping tail.
Time: O(n) | Space: O(1) auxiliary (excluding output)
Gotcha: Use strict `<` in Phase 1 (`intervals[i][1] < new_start`) and inclusive `<=` in Phase 2 (`intervals[i][0] <= new_end`) so touching endpoints like [1, 2] and [2, 5] merge into [1, 5]; unpack `new_start, new_end` and copy sublists so neither `intervals` nor `newInterval` is mutated.
"""


class Solution:
    def insert(
        self, intervals: list[list[int]], newInterval: list[int]
    ) -> list[list[int]]:
        result: list[list[int]] = []
        n = len(intervals)
        i = 0
        new_start, new_end = newInterval[0], newInterval[1]

        while i < n and intervals[i][1] < new_start:
            result.append([intervals[i][0], intervals[i][1]])
            i += 1

        while i < n and intervals[i][0] <= new_end:
            new_start = min(new_start, intervals[i][0])
            new_end = max(new_end, intervals[i][1])
            i += 1
        result.append([new_start, new_end])

        while i < n:
            result.append([intervals[i][0], intervals[i][1]])
            i += 1

        return result


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
        (
            [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]],
            [4, 8],
            [[1, 2], [3, 10], [12, 16]],
        ),
        ([], [5, 7], [[5, 7]]),
        ([[1, 5]], [2, 3], [[1, 5]]),
        ([[1, 5]], [2, 7], [[1, 7]]),
        ([[3, 5], [6, 9]], [1, 2], [[1, 2], [3, 5], [6, 9]]),
        ([[1, 2], [3, 5]], [6, 8], [[1, 2], [3, 5], [6, 8]]),
        ([[1, 2], [5, 6]], [2, 5], [[1, 6]]),
        ([[2, 3], [5, 7]], [1, 10], [[1, 10]]),
        ([[1, 1], [3, 3]], [2, 2], [[1, 1], [2, 2], [3, 3]]),
        ([[1, 1], [3, 3]], [1, 3], [[1, 3]]),
    ]
    for intervals, new_interval, expected in test_cases:
        actual = sol.insert(intervals, new_interval)
        assert actual == expected, (
            f"Failed for intervals={intervals}, newInterval={new_interval}: "
            f"expected {expected}, got {actual}"
        )

    orig_intervals = [[1, 3], [6, 9]]
    orig_new = [2, 5]
    assert sol.insert(orig_intervals, orig_new) == [[1, 5], [6, 9]]
    assert orig_intervals == [[1, 3], [6, 9]], "Input intervals mutated"
    assert orig_new == [2, 5], "newInterval mutated"
    print(f"All {len(test_cases)} test cases + non-mutation check passed.")
