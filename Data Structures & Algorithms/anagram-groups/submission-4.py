class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        d = defaultdict(list)

        for i in range(len(strs)):
            d[tuple(sorted(strs[i]))].append(strs[i])

        print(type(d.values()))

        return list(d.values())