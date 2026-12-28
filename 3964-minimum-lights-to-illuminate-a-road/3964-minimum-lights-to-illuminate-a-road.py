class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        intervals: list[tuple[int, int]] = []

        for i, v in enumerate(lights):
            if v > 0:
                l = i - v if i - v > 0 else 0
                r = i + v if i + v < n - 1 else n - 1
                intervals.append((l, r))

        intervals.sort()
        idx = 0
        m = len(intervals)
        heap: list[int] = []
        cur_r = -1
        pos = 0
        added = 0

        while pos < n:
            while idx < m and intervals[idx][0] <= pos:
                heapq.heappush(heap, -intervals[idx][1])
                idx += 1

            if heap and -heap[0] > cur_r:
                cur_r = -heap[0]

            if cur_r >= pos:
                pos = cur_r + 1
            else:
                j = pos + 1 if pos + 1 < n else n - 1
                added += 1
                pos = j + 2

        return added