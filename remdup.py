from collections import Counter
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        c = Counter(nums)
        l=[];count=0
        for i in nums:
            if i not in l:
                l.append(i)
                count+=1
        le = len(nums)-len(l)
        for i in range(0,le):
            l.append(0)
        nums[:] = l
        return count

        
