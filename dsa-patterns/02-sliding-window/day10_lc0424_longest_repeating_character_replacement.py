"""
Problem: LC 424 - Longest Repeating Character Replacement
Link/Submitted in: https://leetcode.com/problems/longest-repeating-character-replacement/
Pattern: Sliding Window (Variable-Size with Frequency Map)
Invariant: A window [left..right] is valid if and only if (right - left + 1) - max_freq <= k; max_freq only ever needs to track the highest frequency seen in any expanded window, because beating max_len requires a strictly larger max_freq anyway.
Time: O(n) | Space: O(1) auxiliary (at most 26 uppercase English letters; O(min(n, |Σ|)) general)
Gotcha: Do not recompute max(counts.values()) when shrinking left—keeping a stale max_freq preserves correctness and avoids an O(|Σ|) scan per step; use a dict (or fixed [0] * 26 array for 'A'-'Z') and remember k = 0 reduces to the longest contiguous run of identical characters.
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts: dict[str, int] = {}
        left = 0
        max_freq = 0
        max_len = 0

        for right, ch in enumerate(s):
            counts[ch] = counts.get(ch, 0) + 1
            max_freq = max(max_freq, counts[ch])

            while (right - left + 1) - max_freq > k:
                counts[s[left]] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)

        return max_len


if __name__ == "__main__":
    sol = Solution()
    test_cases = [
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("AAAA", 0, 4),
        ("ABCD", 0, 1),
        ("ABCD", 2, 3),
        ("ABCD", 10, 4),
        ("A", 0, 1),
        ("AABCCBB", 2, 5),
        ("ABBB", 2, 4),
        ("BAAAB", 2, 5),
        ("AAABBBCCC", 2, 5),
        ("ABACAB", 1, 3),
    ]
    for s, k, expected in test_cases:
        actual = sol.characterReplacement(s, k)
        assert actual == expected, (
            f"Failed for s={s!r}, k={k}: expected {expected}, got {actual}"
        )
    print(f"All {len(test_cases)} test cases passed.")
