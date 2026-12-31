class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        # Freq initializes an array of arrays for every number
        # from 0 1 2 3 4 5 6

        # *0 will not be used

        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        for num, num_count in count.items():
            freq[num_count].append(num)
        
        solution = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                solution.append(num)
                if len(solution) == k:
                    return solution


        

