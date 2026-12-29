class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        # 가장 큰 수를 고르면 그보다 1 큰 수가 생기므로, 최댓값에서 시작해 1씩 커지는 k개의 수를 고르게 된다
        # 시간 복잡도: O(n)
        return max(nums) * k + k * (k - 1) // 2
