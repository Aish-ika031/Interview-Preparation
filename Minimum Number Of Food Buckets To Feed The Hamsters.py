
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = list(hamsters)
        ans = 0

        for i in range(n):
            if buckets[i] != 'H':
                continue

            if i > 0 and buckets[i - 1] == 'B':
                continue

            if i + 1 < n and buckets[i + 1] == '.':
                buckets[i + 1] = 'B'
                ans += 1

            elif i > 0 and buckets[i - 1] == '.':
                buckets[i - 1] = 'B'
                ans += 1

            else:
                return -1

        return ans
