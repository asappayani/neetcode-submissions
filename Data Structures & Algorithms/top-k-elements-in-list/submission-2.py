from collections import defaultdict
import heapq

class Solution:
    """
    idea 1:
    - iterate through every num in nums O(n)
    - record the frequency for each num in a hashmap O(n)
    - push each key, value pair into a priority queue as (value, key), then the first k will be 
        the k most frequent elements (pushing: O(logn), first k elements: O(nlogk))
    """

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        pq = []
        hashmap = defaultdict(int)

        for num in nums:
            hashmap[num] += 1

        for key, value in hashmap.items():
            heapq.heappush(pq, (value, key))

        return [i[1] for i in heapq.nlargest(k, pq)]
        