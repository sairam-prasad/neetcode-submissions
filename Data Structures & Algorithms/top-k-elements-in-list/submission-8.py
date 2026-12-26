class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter = Counter(nums)

        heap = []
        for item, freq in counter.items():
            heapq.heappush(heap, (freq, item))

            while len(heap)>k:
                heapq.heappop(heap)
        print(heap)
        return [item for freq,item in heap]