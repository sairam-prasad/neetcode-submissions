class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s)!= len(t):
            return False 

        if set(s)!= set(t):
            return False 

        anagram = defaultdict(int)

        for i in range(len(s)):
            anagram[s[i]] +=1 
            anagram[t[i]] -=1 

        for v in anagram.values():
            if v!=0:
                return False 

        return True 