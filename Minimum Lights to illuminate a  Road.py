
class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        active = 0

        for i in range(n):
            active += diff[i]

            if active == 0:
                ans += 1

                active += 1
                right = min(n - 1, i + 2)
                diff[right + 1] -= 1

        return ans
