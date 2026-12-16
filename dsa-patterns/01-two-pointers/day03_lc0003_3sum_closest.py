"""
Problem: LC 16 - 3Sum Closest
Link/Submitted in: https://leetcode.com/problems/3sum-closest/submissions/2218077692/
Pattern: Two Pointers (Sort + Fixed Anchor + Opposite Ends)
Invariant: With nums sorted and i fixed, moving left increases curr and moving right decreases curr; update closest whenever abs(curr - target) shrinks.
Time: O(n^2) | Space: O(1) auxiliary (O(n) for Timsort)
Gotcha: Initialize closest to nums[0] + nums[1] + nums[2] (not 0), loop i up to len(nums) - 2, and use left < right so indices never collide.
"""

class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        closest = nums[0] + nums[1] + nums[2]
        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                curr = nums[i] + nums[left] + nums[right]
                if abs(curr - target) < abs (closest - target):
                    closest = curr
                if curr < target: left += 1
                elif curr > target: right -= 1
                else: return curr
        return closest