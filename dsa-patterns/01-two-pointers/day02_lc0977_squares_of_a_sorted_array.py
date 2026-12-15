"""
Problem: LC 977 - Squares of a Sorted Array
Link/Submitted in: https://leetcode.com/problems/squares-of-a-sorted-array/
Pattern: Two Pointers (Opposite Ends, Fill From Back)
Invariant: Largest squared value always sits at either start or end; write it at currPos and shrink inward.
Time: O(n) | Space: O(1) auxiliary (O(n) output list)
Gotcha: Use start <= end so the final meeting element gets written to index 0.
"""


class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        start = 0
        res = [0] * len(nums)
        currPos = len(nums) - 1
        end = len(nums) - 1
        while (start <= end):
            if (abs(nums[start]) > abs(nums[end])):
                res[currPos] =  nums[start]*nums[start]
                start += 1

            else:
                res[currPos] = nums[end] * nums[end]
                end -= 1
            currPos -= 1
        return res