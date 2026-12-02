class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hash_list={}
        for i in nums:
            hash_list[i]=hash_list.get(i,0)+1
        return max(hash_list, key=hash_list.get)

