class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        # 정렬하면 앞쪽 k개가 가장 작은 수들, 뒤쪽 k개가 가장 큰 수들이다. 큰 쪽의 합이 늘 작지 않으므로 절댓값을 씌울 필요가 없다
        # 시간 복잡도: O(n log n)
        ordered = sorted(nums)
        return sum(ordered[-k:]) - sum(ordered[:k])
