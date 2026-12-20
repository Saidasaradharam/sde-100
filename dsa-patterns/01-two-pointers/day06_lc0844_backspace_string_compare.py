"""
Problem: LC 844 - Backspace String Compare
Link/Submitted in: https://leetcode.com/problems/backspace-string-compare/
Pattern: Two Pointers (Reverse Scan)
Invariant: All characters after i in s and after j in t have been matched or deleted; after the inner skip loops, i and j each point to the next surviving character (or < 0 if exhausted).
Time: O(m + n) | Space: O(1)
Gotcha: Use `i >= 0 or j >= 0` (not `and`) in the outer loop so remaining `#` characters in the longer string are still processed; check `i < 0 and j < 0` before `i < 0 or j < 0` before indexing `s[i]` and `t[j]`.
"""


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        i, j = len(s) - 1, len(t) - 1

        while i >= 0 or j >= 0:
            skip_s = 0
            while i >= 0:
                if s[i] == "#":
                    skip_s += 1
                    i -= 1
                elif skip_s > 0:
                    skip_s -= 1
                    i -= 1
                else:
                    break

            skip_t = 0
            while j >= 0:
                if t[j] == "#":
                    skip_t += 1
                    j -= 1
                elif skip_t > 0:
                    skip_t -= 1
                    j -= 1
                else:
                    break

            if i < 0 and j < 0:
                return True
            if i < 0 or j < 0:
                return False
            if s[i] != t[j]:
                return False

            i -= 1
            j -= 1

        return True