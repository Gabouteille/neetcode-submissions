class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        maps = {}
        mapt = {}
        for char in s:
            if char in maps:
                maps[char]+=1
            else: 
               maps[char]=1 
        for char in t:
            if char in mapt:
                mapt[char]+=1
            else:
                mapt[char]=1
        return mapt==maps