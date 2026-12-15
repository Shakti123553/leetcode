class Solution:
    def climbStairs(self, n: int) -> int:
        list1 = [1, 2]

        for i in range(2, n):
            list1.append(list1[i-1] + list1[i-2])

        return list1[n-1]