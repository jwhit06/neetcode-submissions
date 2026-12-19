class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # This is a dictionary where the keys are a counter for each string
        # i.e. "apple" -> {'a': 1,'e': 1, 'l': 1, 'p': 2} where that list
        # would be the key

        anagramList = defaultdict(list)

        # The key should correspond to a list of strings that have the same
        # count, which are pulled from the input list of strings

        # For every string in the list of input string, we want to know if
        # another string with the same count already exists in our anagram
        # list

        for s in strs:

            # Set a variable to hold the count of the current string being
            # iterated over
            currentString = [0] * 26

            # Take the count of that string
            for char in s:
                currentString[ord(char) - ord('a')] += 1

            # Check if that count already exists in the list
            anagramList[tuple(currentString)].append(s)
        
        return list(anagramList.values())
        

