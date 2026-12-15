"""
Problem: LC 15 - 3Sum
Link: https://leetcode.com/problems/3sum/
Submitted in: https://neetcode.io/problems/three-integer-sum/history?submissionIndex=1
Pattern: Two Pointers (Sort + Fixed Anchor + Converging Pointers)
Invariant: Sorting lets us skip duplicate anchors and shift start/end monotonically toward 0.
Time: O(n^2) | Space: O(1) auxiliary (O(n) Timsort buffer, excluding output)
Gotcha: Skip duplicates with while loops on both start and end after finding a valid triplet.
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)-2):
            target = nums[i]
            if  i > 0 and target == nums[i - 1]:
                continue
            start, end = i+1, len(nums)-1
            while(start < end):
                l = []
                l.append(target)
                val = target + nums[start] + nums[end]
                if (val == 0):
                    l.append(nums[start])
                    l.append(nums[end])
                    start += 1
                    end -= 1
                    res.append(l)
                    while start < end and nums[start] == nums[start - 1]:
                        start += 1
                    while start < end and nums[end] == nums[end + 1]:
                        end -= 1

                elif (val < 0):
                    start +=1
                else:
                    end -= 1
        return res