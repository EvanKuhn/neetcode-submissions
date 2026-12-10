class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = stones
        heapq.heapify_max(heap)

        while len(heap) > 1:
            y = heapq.heappop_max(heap)
            x = heapq.heappop_max(heap)

            if x == y:
                pass # both stones destroyed
            elif x < y:
                heapq.heappush_max(heap, y-x)
        
        return heap[0] if heap else 0
