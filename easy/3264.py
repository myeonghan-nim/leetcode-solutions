class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        # (값, 인덱스)를 최소 힙에 담으면 가장 작은 값이, 값이 같으면 앞에 있는 것이 먼저 나온다. 꺼내서 곱한 뒤 다시 넣기를 k번 한다
        # 시간 복잡도: O(n + k log n)
        heap = [(num, i) for i, num in enumerate(nums)]
        heapify(heap)
        for _ in range(k):
            num, i = heappop(heap)
            nums[i] = num * multiplier
            heappush(heap, (nums[i], i))
        return nums
