class Solution:
    def addDigits(self, num: int) -> int:
        
        def func(num):
            som=0
            while(num!=0):
                som=som + (num%10)
                num=num//10
            
            if som>=10:
                return func(som)  
            else:
                return som
            
        return func(num)
            

        