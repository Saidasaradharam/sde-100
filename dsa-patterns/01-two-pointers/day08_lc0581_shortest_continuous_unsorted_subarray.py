"""
Problem: LC 581 - Shortest Unsorted Continuous Subarray
Link/Submitted in: https://leetcode.com/problems/shortest-unsorted-continuous-subarray/
Pattern: Two Pointers (Two-Pass Linear Boundary Scan)
Invariant: Left-to-right pass maintains max_seen over [0..i-1], so any nums[i] < max_seen is out of order and pushes the right boundary `end`; right-to-left pass maintains min_seen over [i+1..n-1], so any nums[i] > min_seen pushes the left boundary `start`.
Time: O(n) | Space: O(1) auxiliary
Gotcha: Use strict `<` and `>` (not `<=` / `>=`) so already-sorted duplicates like [1, 2, 2, 2] return 0 while out-of-order duplicates like [1, 3, 2, 2, 2] still push `end` to index 4; return 0 early when `end == -1` to skip Pass 2 on sorted inputs.
"""


class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1:
            return 0

        # Pass 1 (left -> right): rightmost index smaller than a previous max
        end = -1
        max_seen = nums[0]
        for i in range(1, n):
            if nums[i] < max_seen:
                end = i
            else:
                max_seen = nums[i]

        # Already sorted in non-decreasing order
        if end == -1:
            return 0

        # Pass 2 (right -> left): leftmost index larger than a following min
        start = n - 1
        min_seen = nums[-1]
        for i in range(n - 2, -1, -1):
            if nums[i] > min_seen:
                start = i
            else:
                min_seen = nums[i]

        return end - start + 1


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([2, 6, 4, 8, 10, 9, 15], 5),
        ([1, 2, 3, 4], 0),
        ([1], 0),
        ([1, 3, 2, 2, 2], 4),
        ([1, 2, 2, 2], 0),
        ([2, 1], 2),
        ([5, 4, 3, 2, 1], 5),
        ([2, 3, 3, 2, 4], 3),
        ([-1, -5, -3, 0, 2], 3),
    ]
    for nums, expected in test_cases:
        actual = sol.findUnsortedSubarray(nums)
        assert actual == expected, f"Failed for {nums}: expected {expected}, got {actual}"
    print(f"All {len(test_cases)} test cases passed.")
