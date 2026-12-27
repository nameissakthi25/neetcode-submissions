class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams={}
        for i,x in enumerate(strs):
            count=[0]*26
            for ch in x:
                count[ord(ch) - ord("a")] += 1
            key=tuple(count)
            if key not in anagrams:
                anagrams[key]=[]
            anagrams[key].append(x)
        return(list(anagrams.values()))
