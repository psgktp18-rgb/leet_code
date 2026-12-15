class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        j=len(s)-1
        f=0
        while i<=j:
            if s[i]==s[j]:
                return i
                f=1
            i+=1
            j-=1
        if f==0:
            return(-1)