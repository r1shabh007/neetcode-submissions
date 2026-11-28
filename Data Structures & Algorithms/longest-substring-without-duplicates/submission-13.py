class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        maxlen = 0
        seen = [-1] * 128
        for i, c in enumerate(s):
            if seen[ord(c)] == -1:
                length += 1
            else:
                length = min(i - seen[ord(c)], length + 1)
            seen[ord(c)] = i
            maxlen = max(maxlen, length)
        return maxlen