class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
       hash_set=set(nums1)
       result=[]
       for i in nums2:
        if i in hash_set:
            result.append(i)
            hash_set.remove(i)
       return result
    
    



        