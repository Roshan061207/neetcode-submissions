class Solution:
    def frequencySort(self, s: str) -> str:
        seen={}
        for i  in s:
            seen[i]=seen.get(i,0)+1
        ranked=sorted(seen.items(),key=lambda pair:pair[1],reverse=True)
        return "".join(char*count for char ,count in  ranked)
        