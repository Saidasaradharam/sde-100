"""
Problem: LC 18 - 4Sum
Link/Submitted in: https://leetcode.com/problems/4sum/
Pattern: Two Pointers (Sorting + Fixed Pair + Inner Two-Pointer Sweep)
Invariant: nums is sorted; for each deduplicated pair (i, j), any remaining valid pair summing to target - nums[i] - nums[j] must lie within [left..right].
Time: O(n^3) | Space: O(1) auxiliary (excluding Timsort and output)
Gotcha: Skip duplicate j values only when `j > i + 1` (not `j > 0`) so inputs like [2, 2, 2, 2] are not skipped; guard the duplicate-skipping inner loops with `left < right` before indexing.
"""


class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        result = []

        for i in range(n - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n - 2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                left = j + 1
                right = n - 1

                while left < right:
                    total = nums[i] + nums[j] + nums[left] + nums[right]

                    if total == target:
                        result.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        right -= 1

                        while left < right and nums[left] == nums[left - 1]:
                            left += 1

                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1

                    elif total < target:
                        left += 1
                    else:
                        right -= 1

        return result