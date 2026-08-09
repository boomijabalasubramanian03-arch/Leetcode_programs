class Solution:
    def isValid(self, s: str) -> bool:
        b = {"(":")","[":"]","{":"}"}
        flag = False
        '''j = len(s)
        while j>0:
            for i in range(0,len(s)-1):
                if s[i] in b and b[s[i]] in s:
                    flag = True
                if s[i] in b and s[i+1] in [k for k in b.values() if k!=b[s[i]]]:
                    flag = False
                if s[i] in b.values() and s[i+1] in b.keys():
                    flag = False
                if s[i] in b.keys() and s[i+1] not in b.values():
                    flag = False
                
            j-=1   
        return flag'''
        while "()" in s or "{}" in s or "[]" in s:
            s = s.replace("()","").replace("{}","").replace("[]","")
        return s == ""

        
