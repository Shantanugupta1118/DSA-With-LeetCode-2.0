from collections import deque

class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k<=1:
            return 0
        q = deque()
        prod = 1
        count = 0

        for x in nums:
            q.append(x)
            prod *= x

            while q and prod >= k:
                prod //= q.popleft()
            count += len(q)

        return count