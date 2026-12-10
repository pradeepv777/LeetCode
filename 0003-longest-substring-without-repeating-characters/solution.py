class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        overall_max = 0
        seen = set()

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            overall_max = max(overall_max, right - left + 1)

        return overall_max


        