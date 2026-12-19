import heapq

class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):
        projects = []

        for i in range(len(profits)):
            projects.append((capital[i], profits[i]))

        projects.sort()

        max_heap = []
        j = 0

        for _ in range(k):
            while j < len(projects) and projects[j][0] <= w:
                heapq.heappush(max_heap, -projects[j][1])
                j += 1

            if not max_heap:
                break

            w += -heapq.heappop(max_heap)

        return w
