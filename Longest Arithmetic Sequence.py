
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 2:
            return n

        left = [0] * n
        right = [0] * n

        for i in range(1, n):
            left[i] = nums[i] - nums[i - 1]

        for i in range(n - 2, -1, -1):
            right[i] = nums[i + 1] - nums[i]

        ans = 2

        for i in range(1, n - 1):
            if left[i - 1] == right[i + 1]:
                ans = max(ans, 3)

        return ans
