class Solution:
    def firstMatchingIndex(self, s: str) -> int:

        mn_idx = float("inf")
        
        for i in range(len(s)):

            val = len(s) - i - 1

            if s[i] == s[val]:

                mn_idx = min(mn_idx , i)

        return mn_idx if mn_idx != float("inf") else -1
