import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        



        freq = {}

        # Count frequency
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Get K most frequent elements
        result = heapq.nlargest(k, freq, key=freq.get)

        return result
