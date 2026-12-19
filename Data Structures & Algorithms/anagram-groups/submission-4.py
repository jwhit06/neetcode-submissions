class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagramList = defaultdict(list)

        for s in strs:

            currentString = [0] * 26

            for char in s:
                currentString[ord(char) - ord('a')] += 1

            anagramList[tuple(currentString)].append(s)
        
        return list(anagramList.values())
        

