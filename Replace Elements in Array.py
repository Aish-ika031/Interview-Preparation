
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        d1 = {}

        for i in range(len(nums)):
            d1[nums[i]] = i

        for a, b in operations:
            idx = d1[a]

            nums[idx] = b

            d1[b] = idx
            del d1[a]

        return nums
