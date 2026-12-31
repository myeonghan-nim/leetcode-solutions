class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        # 나머지가 1이면 1을 빼고, 2면 1을 더하면 된다. 3의 배수가 아닌 수마다 한 번씩만 필요하다
        # 시간 복잡도: O(n)
        return sum(num % 3 != 0 for num in nums)
