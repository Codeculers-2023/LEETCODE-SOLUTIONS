import math

class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2147483647   #  2^31 - 1
        INT_MIN = -2147483648  # -2^31
        
        res = 0
        while x != 0:
            
            digit = int(math.fmod(x, 10))
            x = int(x / 10)
            
           
            if res > INT_MAX // 10 or (res == INT_MAX // 10 and digit > 7):
                return 0
            
            
            if res < int(INT_MIN / 10) or (res == int(INT_MIN / 10) and digit < -8):
                return 0
            
            res = res * 10 + digit
            
        return res
        

