class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        f=Counter(bulbs)
        ans=[]
        for i in f:
            if f[i]%2!=0:
                ans.append(i)
        return sorted(ans)