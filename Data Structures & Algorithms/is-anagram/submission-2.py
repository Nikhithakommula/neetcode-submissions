class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq={}
        freq1={}
        if len(s)!=len(t):
            return False
        for i in s:
            freq[i]=freq.get(i,0)+1
        for j in t:
            freq1[j]=freq1.get(j,0)+1
        if freq == freq1:
            return True
        return False

        