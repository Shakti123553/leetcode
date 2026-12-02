class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hash_list={}
        for i in nums:
            if i in hash_list:
                return True
            else:
                hash_list[i]=1
        return False


                
        