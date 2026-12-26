class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        sub=[]
        maxlength=0

        for right in range(len(s)):
            while s[right] in sub:
                sub.remove(s[left])
                left+=1
            sub.append(s[right])
            maxlength=max(maxlength,len(sub))

        return maxlength



            


        