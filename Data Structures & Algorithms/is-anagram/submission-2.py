class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count={}
        if len(s)!=len(t):
            return False
        for i in s:
            count[i]=count.get(i,0)+1
        for j in t:
            if j not  in count or count[j]==0:
                return False
            count[j]-=1
        return True
        