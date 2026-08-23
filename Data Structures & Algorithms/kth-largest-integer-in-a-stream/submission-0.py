import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        # min heap
        self.heap = []

        # adding elements to the heap btw
        for num in nums:
            self.add(num) 

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        else:
            heapq.heappushpop(self.heap, val)
        
        k_max = self.heap[0] # smallest in heap is kth largest
        # print(self.heap)
        return k_max
    
       