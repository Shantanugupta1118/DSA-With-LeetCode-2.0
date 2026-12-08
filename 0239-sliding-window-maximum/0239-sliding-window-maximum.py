# from collections import deque

# class Solution:
#     def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
#         dq = deque()
#         i, j = 0, 0
#         ans = []
#         n = len(nums)

#         while j<n:
#             while not dq and nums[dq[-1]] < nums[j]:
#                 dq.popleft()
#             dq.append(nums[j])
#             if j-i+1 == k:
#                 ans.append(dq[0])
#             if dq[0] == nums[i]:
#                 dq.popleft()
#                 i+= 1
#             j += 1
#         return ans


from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = deque()  # Stores actual values in decreasing order
        i, j = 0, 0
        ans = []
        n = len(nums)

        while j < n:
            while dq and dq[-1] < nums[j]:
                dq.pop()
                
            dq.append(nums[j])
            if j - i + 1 == k:
                ans.append(dq[0])
                if dq[0] == nums[i]:
                    dq.popleft()
                i += 1
                
            j += 1
            
        return ans

                    