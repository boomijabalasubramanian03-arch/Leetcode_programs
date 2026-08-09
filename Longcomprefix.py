class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs: 
            return ""
        res = strs[0]
        for i in range(1, len(strs)):
            temp = []
            for j in range(min(len(res), len(strs[i]))):
                if res[j] == strs[i][j]:
                    temp.append(res[j])
                else:
                    break
            res = "".join(temp)    
        return res
