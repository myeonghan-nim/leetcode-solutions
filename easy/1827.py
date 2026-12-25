class Solution:
    def minOperations(self, nums: List[int]) -> int:
        # 왼쪽부터 보면서 각 값을 적어도 앞의 값 + 1이 되도록 올리고, 올린 만큼을 더한다
        # 시간 복잡도: O(n)
        operations = 0
        prev = 0
        for num in nums:
            prev = max(prev + 1, num)
            operations += prev - num
        return operations
