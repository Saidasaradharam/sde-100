"""
Problem: LC 167 - Two Sum II - Input Array Is Sorted
Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
Submitted in: https://neetcode.io/problems/two-integer-sum-ii/history?submissionIndex=1
Pattern: Two Pointers
Invariant: Sorted array lets us shrink from both ends (left++ if sum < target, right-- if sum > target).
Time: O(n) | Space: O(1)
Gotcha: Return 1-based indices [left + 1, right + 1].
"""

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        start = 0
        end = len(numbers)-1
        while (start < end):
        
            if (numbers[start] + numbers[end] == target):
                return [start +1 , end + 1]
            elif (numbers[start] + numbers[end] < target):
                start += 1
            else:
                end -= 1
        return [-1,-1]
        