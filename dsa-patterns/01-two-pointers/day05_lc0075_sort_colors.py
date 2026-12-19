"""
Problem: LC 75 - Sort Colors
Link/Submitted in: https://leetcode.com/problems/sort-colors/
Pattern: Two Pointers (3-Way Partition / Dutch National Flag)
Invariant: Elements before start are 0, elements in [start..currCursor-1] are 1, elements after end are 2, and [currCursor..end] is unexamined.
Time: O(n) | Space: O(1)
Gotcha: Do not increment currCursor after swapping a 2 with nums[end] because the swapped-in element is unexamined; put bounds checks before array indexing in pre-loops to avoid IndexError.
"""

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        start, end = 0, len(nums) - 1
        while start <= end and nums[start] == 0:
            start += 1
        while end >= start and nums[end] == 2 :
            end -= 1
        currCursor = start
        while currCursor <= end:
            if nums[currCursor] == 2: 
                nums[currCursor], nums[end] = nums[end], nums[currCursor]
                end -= 1
            elif nums[currCursor] == 0:
                nums[currCursor], nums[start] = nums[start], nums[currCursor]
                start += 1
                currCursor += 1
            else:
                currCursor += 1