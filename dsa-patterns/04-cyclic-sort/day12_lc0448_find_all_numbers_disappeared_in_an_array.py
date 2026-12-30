"""
Problem: LC 448 - Find All Numbers Disappeared in an Array
Link/Submitted in: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
Pattern: In-Place Index Marking (Sign Negation)
Invariant: Every value in nums lies in [1, n] (strictly positive); after Pass 1, nums[idx] is negative if and only if (idx + 1) appeared at least once in nums, while abs(nums[idx]) preserves the original value stored at idx.
Time: O(n) | Space: O(1) (extra space excluding the output list; Pass 2 restores original signs)
Gotcha: Use `abs(num) - 1` when computing `idx` because an earlier iteration may already have negated the slot you are reading; guard with `if nums[idx] > 0:` before negating so duplicate values do not flip the sign back to positive and look missing; restore negated entries (`nums[i] = -num`) in Pass 2 so the caller's input list is left unmutated.
"""


class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        for num in nums:
            idx = abs(num) - 1
            if nums[idx] > 0:
                nums[idx] = -nums[idx]

        missing: list[int] = []
        for i, num in enumerate(nums):
            if num > 0:
                missing.append(i + 1)
            else:
                nums[i] = -num

        return missing


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ([4, 3, 2, 7, 8, 2, 3, 1], [5, 6]),
        ([1, 1], [2]),
        ([2, 2], [1]),
        ([1], []),
        ([], []),
        ([1, 2, 3], []),
        ([3, 2, 1], []),
        ([3, 3, 3], [1, 2]),
        ([1, 1, 1, 1], [2, 3, 4]),
        ([4, 4, 4, 4], [1, 2, 3]),
        ([1, 2, 2, 4], [3]),
        ([10, 2, 5, 10, 9, 1, 1, 4, 3, 7], [6, 8]),
    ]
    for nums, expected in test_cases:
        actual = sol.findDisappearedNumbers(nums)
        assert actual == expected, (
            f"Failed for {nums}: expected {expected}, got {actual}"
        )

    original = [4, 3, 2, 7, 8, 2, 3, 1]
    assert sol.findDisappearedNumbers(original) == [5, 6]
    assert original == [4, 3, 2, 7, 8, 2, 3, 1], "Input list was mutated"
    print(f"All {len(test_cases)} test cases + non-mutation check passed.")
