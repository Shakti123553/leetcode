class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hash_list=[0]*26
        for i in range(len(s)):
            hash_list[ord(s[i])-97] += 1
            hash_list[ord(t[i])-97] -=1
        for i in hash_list:
            if i!=0:
                return False
        return True

        
        