class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        hash_map=[0]*((len(nums))+1)
        for i in nums:
            hash_map[i]=1
        for i in range (0,len(hash_map)):
            if hash_map[i] != 1:
                return i
        