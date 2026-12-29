class Solution:
    def hasTrailingZeros(self, nums: List[int]) -> bool:
        # OR의 맨 끝 비트가 0이려면 고른 수가 모두 짝수여야 하므로, 짝수가 둘 이상 있는지만 본다
        # 시간 복잡도: O(n)
        return sum(num % 2 == 0 for num in nums) >= 2
