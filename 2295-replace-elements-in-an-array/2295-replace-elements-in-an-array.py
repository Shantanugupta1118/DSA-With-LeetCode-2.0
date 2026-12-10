class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hashMap = {}
        
        for idx, n in enumerate(nums):
            hashMap[n] = idx

        for old_val, new_val in operations:
            idx = hashMap[old_val]
            nums[idx] = new_val
            hashMap[new_val] = idx
        return nums