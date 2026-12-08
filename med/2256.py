class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        # 앞쪽 합을 한 칸씩 늘려 가며 전체 합에서 빼 뒤쪽 합을 구하면, 매 인덱스의 두 평균을 O(1)에 계산할 수 있다
        # 시간 복잡도: O(n)
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_index, best_diff = 0, math.inf
        for i, num in enumerate(nums):
            prefix += num
            right_count = n - i - 1
            # 마지막 인덱스에서는 뒤쪽 원소가 0개라 평균을 0으로 친다
            right_avg = (total - prefix) // right_count if right_count else 0
            diff = abs(prefix // (i + 1) - right_avg)
            if diff < best_diff:
                best_index, best_diff = i, diff
        return best_index
