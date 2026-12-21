class Solution:
    def calculateScore(self, word: str, chars: str, limits: List[int]) -> int:
        limit_map = {chars[i]: limits[i] for i in range(len(chars))}

        count = {}
        score = 0

        for ch in word:
            if ch in limit_map:
                count[ch] = count.get(ch, 0) + 1

                if count[ch] <= limit_map[ch]:
                    score += 1

        return score
