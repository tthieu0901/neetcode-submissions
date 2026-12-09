class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for str in strs:
            sortedStr = ''.join(sorted(str))
            groups[sortedStr].append(str)

        return list(groups.values())