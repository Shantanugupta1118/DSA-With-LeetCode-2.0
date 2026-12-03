class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        res = []
        nums = sorted(nums)

        for i in range(n-2):
            if(i==0 or i>0 and nums[i]!=nums[i-1]):
                start, end = i+1, n-1
                while start < end:
                    tripleSum = nums[i] + nums[start] + nums[end]
                    if tripleSum == 0:
                        res.append([nums[i], nums[start], nums[end]])
                        while start<end and nums[start] == nums[start+1]:
                            start +=1
                        while start<end and nums[end] == nums[end-1]:
                            end -= 1
                        start += 1
                        end -= 1
                    elif tripleSum > 0:
                        end -= 1
                    else:
                        start += 1
        return res
                                                
