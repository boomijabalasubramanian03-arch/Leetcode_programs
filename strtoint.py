class Solution:
    def myAtoi(self, s: str) -> int:
        l = len(s)
        i = 0
        c = 0 
        sign = 1
        while i < l and s[i] == ' ':
            i += 1   
        if i == l:
             return 0
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1
        while i < l:
            if ord(s[i]) >= 48 and ord(s[i]) <= 57:
                c = c * 10 + (ord(s[i]) - 48)
                i += 1
            else:
                break
        res = c * sign
        if res < -2**31: 
            return -2**31
        if res > 2**31 - 1: 
            return 2**31 - 1
        return res

                
