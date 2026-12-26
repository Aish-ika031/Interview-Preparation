class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        cnt = Counter(bulbs)

        res = []

        for i in cnt:

            if cnt[i] % 2:

                res.append(i)

        return sorted(res)
