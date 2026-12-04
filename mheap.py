
import heapq

# Min Heap
min_heap = []

heapq.heappush(min_heap, 30)
heapq.heappush(min_heap, 10)
heapq.heappush(min_heap, 20)

print("Min Heap:", min_heap)

print("Deleted:", heapq.heappop(min_heap))
print("After deletion:", min_heap)


# Max Heap
max_heap = []

heapq.heappush(max_heap, -30)
heapq.heappush(max_heap, -10)
heapq.heappush(max_heap, -20)

print("Max Heap:", [-x for x in max_heap])

print("Deleted:", -heapq.heappop(max_heap))
print("After deletion:", [-x for x in max_heap])
