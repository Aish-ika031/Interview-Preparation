
class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26

        current = 0
        result = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')

            current += i - last[idx]

            last[idx] = i

            result += current

        return result
