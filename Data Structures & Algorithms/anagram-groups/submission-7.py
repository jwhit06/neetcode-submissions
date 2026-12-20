class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        solution = defaultdict(list)

        for word in strs:
            word_to_chars = [0] * 26
            for char in word:
                word_to_chars[ord(char) - ord('a')] += 1
            solution[tuple(word_to_chars)].append(word)
        return list(solution.values())