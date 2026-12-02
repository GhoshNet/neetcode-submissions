class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        group = {}
        for char in strs:
            sorting = tuple(sorted(char))
            if sorting not in group:
                group[sorting] = [char]
            else:
                group[sorting].append(char)
            
        return list(group.values())
            
                