"""
Problem: LC 713 - Subarray Product Less Than K
Link/Submitted in:https://leetcode.com/problems/subarray-product-less-than-k/
Pattern: Sliding Window / Two Pointers (Variable Window)
Invariant: Maintain window [left..right] with product < k; once valid, every subarray ending at right starting from left..right is valid (right - left + 1 new subarrays).
Time: O(n) | Space: O(1)
Gotcha: Return 0 immediately if k <= 1 (since nums[i] >= 1, no product can be < 1, and this prevents left from running past right while shrinking).
"""

class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        res = 0
        if k <= 1: return 0
        prod = 1
        left = 0
        for right in range (len(nums)):
            prod *= nums[right]
            while prod >= k:
                prod //= nums[left]
                left += 1
            res += right - left + 1
        return res