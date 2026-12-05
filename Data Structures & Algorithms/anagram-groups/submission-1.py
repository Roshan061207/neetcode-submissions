class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen={}
        for i in strs:
            arranged_words="".join(sorted(i))
            if arranged_words not in seen:
                seen[arranged_words]=[]
            seen[arranged_words].append(i)
        return list(seen.values())
        