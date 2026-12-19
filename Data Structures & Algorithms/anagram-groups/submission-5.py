class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = {}

        for s in strs:
            sorted_s = sorted(s)
            sorted_string = ''.join(sorted_s)
            if sorted_string not in res:
                res[sorted_string] = [s]
            else:
                res[sorted_string].append(s)

        return list(res.values())
