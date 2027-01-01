# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        
        l ,r = 1 , n

        f1 = n

        while l <= r:

            m = (l+r) // 2

            if isBadVersion(mid):

                f1 = mid

                r = mid + 1

            else:

                l = mid +1 

        return f1
