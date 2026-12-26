"""
Problem: LC 209 - Minimum Size Subarray Sum
Link/Submitted in: https://leetcode.com/problems/minimum-size-subarray-sum/
Pattern: Sliding Window (Variable-Size Expand & Shrink)
Invariant: All elements in nums are positive, so expanding right strictly increases window_sum and shrinking left strictly decreases it; after the inner while loop finishes, [left..right] has window_sum < target and every valid window ending at right has already been checked.
Time: O(n) | Space: O(1) auxiliary
Gotcha: Sliding window relies on strictly positive values—negative numbers break monotonicity (pivot to prefix sums + monotonic deque, LC 862); initialize min_len = n + 1 as a sentinel so returning 0 when no valid subarray exists avoids float("inf").
"""


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n = len(nums)
        left = 0
        window_sum = 0
        min_len = n + 1

        for right, val in enumerate(nums):
            window_sum += val

            while window_sum >= target:
                min_len = min(min_len, right - left + 1)
                window_sum -= nums[left]
                left += 1

        return 0 if min_len == n + 1 else min_len


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        (7, [2, 3, 1, 2, 4, 3], 2),
        (4, [1, 4, 4], 1),
        (11, [1, 1, 1, 1, 1, 1, 1, 1], 0),
        (11, [1, 2, 3, 4, 5], 3),
        (15, [1, 2, 3, 4, 5], 5),
        (5, [5], 1),
        (6, [5], 0),
        (100, [10, 20, 30, 150, 1], 1),
        (7, [2, 3, 1, 1, 1], 4),
        (7, [1, 1, 1, 1, 7], 1),
    ]
    for target, nums, expected in test_cases:
        actual = sol.minSubArrayLen(target, nums)
        assert actual == expected, (
            f"Failed for target={target}, nums={nums}: expected {expected}, got {actual}"
        )
    print(f"All {len(test_cases)} test cases passed.")
