class Solution:
    def reverse(self, x: int) -> int:
        str1 = str(x)
        if str1[0] == '-':
            res = int(str1[0] + str1[:0:-1])
        else:
            res = int(str1[::-1])
        if res < -2**31 or res > 2**31 - 1:
            return 0
        return res

           
        
        
