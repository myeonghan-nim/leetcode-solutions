class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        # 인접 쌍을 (합, 왼쪽 인덱스)로 최소 힙에 넣어 합이 가장 작고 가장 왼쪽인 쌍을 꺼내고, 지운 원소는 이전·다음 인덱스 배열로 건너뛴다. 합친 자리 주변 세 쌍만 보고 '내림 쌍' 수를 갱신한다
        # 시간 복잡도: O(n log n)
        n = len(nums)
        prev_index = list(range(-1, n - 1))
        next_index = list(range(1, n + 1))
        removed = [False] * n
        heap = [(nums[i] + nums[i + 1], i) for i in range(n - 1)]
        heapify(heap)
        bad = sum(nums[i] > nums[i + 1] for i in range(n - 1))
        ops = 0
        while bad:
            pair_sum, left = heappop(heap)
            right = next_index[left]
            # 합치기 전에 넣어 둔 낡은 항목은 지금 상태의 쌍과 맞지 않으므로 버린다
            if removed[left] or right == n or nums[left] + nums[right] != pair_sum:
                continue
            before, after = prev_index[left], next_index[right]
            bad -= (before >= 0 and nums[before] > nums[left]) + (nums[left] > nums[right]) + (after < n and nums[right] > nums[after])
            nums[left] = pair_sum
            removed[right] = True
            next_index[left] = after
            if after < n:
                prev_index[after] = left
            bad += (before >= 0 and nums[before] > nums[left]) + (after < n and nums[left] > nums[after])
            if before >= 0:
                heappush(heap, (nums[before] + nums[left], before))
            if after < n:
                heappush(heap, (nums[left] + nums[after], left))
            ops += 1
        return ops
