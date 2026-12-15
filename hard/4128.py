class Solution:
    def rangeWeightedSum(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        # 가중치에서 구간 시작점을 떼어 낸다: Σ(i - l + 1)·nums[i] = Σ(i + 1)·nums[i] - l·Σnums[i]. 두 합을 펜윅 트리 두 개로 관리하면 값 변경과 구간 질의가 모두 O(log n)이다. q는 len(queries)이다
        # 시간 복잡도: O((n + q) log n)
        n = len(nums)
        plain = [0] * (n + 1)
        weighted = [0] * (n + 1)  # 원소가 nums[i]가 아니라 (i + 1)·nums[i]인 트리

        def add(index: int, delta: int) -> None:
            i = index + 1
            while i <= n:
                plain[i] += delta
                weighted[i] += delta * (index + 1)
                i += i & -i

        def prefix(count: int) -> tuple[int, int]:
            plain_sum = weighted_sum = 0
            while count:
                plain_sum += plain[count]
                weighted_sum += weighted[count]
                count -= count & -count
            return plain_sum, weighted_sum

        for index, value in enumerate(nums):
            add(index, value)

        result = []
        for kind, first, second in queries:
            if kind == 1:
                add(first, second - nums[first])
                nums[first] = second
            else:
                right_plain, right_weighted = prefix(second + 1)
                left_plain, left_weighted = prefix(first)
                result.append(right_weighted - left_weighted - first * (right_plain - left_plain))
        return result
