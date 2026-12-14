"""
Problem: LC 26 - Remove Duplicates from Sorted Array
Link/submitted in: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Pattern: Two Pointers (Same-Direction Read/Write)
Invariant: nums[0..p1] holds unique sorted elements seen so far; p2 scans ahead.
Time: O(n) | Space: O(1)
Gotcha: Return p1 + 1 (count of unique elements), not the last index p1.
"""

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        p1 = 0
        p2 = 1
        length = len(nums)
        while(p2 < length):
            if (nums[p1] == nums[p2]):
                p2 += 1
            else:
                p1 += 1
                nums[p1] = nums[p2]
                p2 += 1
        return p1+1       
        
