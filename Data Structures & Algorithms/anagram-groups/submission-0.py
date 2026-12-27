class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams={}
        for i,x in enumerate(strs):
            key="".join(sorted(x))
            if key not in anagrams:
                anagrams[key]=[]
            anagrams[key].append(x)
        return(list(anagrams.values()))
