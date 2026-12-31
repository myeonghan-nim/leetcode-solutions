class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        # Alice는 한 자리 수의 합과 두 자리 수의 합 중 큰 쪽을 고르면 되므로, 두 합이 같을 때만 이길 수 없다
        # 시간 복잡도: O(n)
        single_sum = sum(num for num in nums if num < 10)
        return single_sum * 2 != sum(nums)
