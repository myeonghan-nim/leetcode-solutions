class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        # 값을 키울 수는 없으므로 k보다 작은 수가 있으면 불가능하다. 한 번에 가장 큰 값만 그다음 값으로 내릴 수 있어, k보다 큰 서로 다른 값의 개수가 답이다
        # 시간 복잡도: O(n)
        if min(nums) < k:
            return -1
        return len(set(nums) - {k})
