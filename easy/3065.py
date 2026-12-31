class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        # 가장 작은 수부터 지우므로 k보다 작은 수가 모두 지워질 때 끝난다. k보다 작은 수의 개수가 답이다
        # 시간 복잡도: O(n)
        return sum(num < k for num in nums)
