class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        # 전체 합에서 중복을 뺀 합을 빼면 중복된 수가 나오고, 1부터 n까지의 합에서 중복을 뺀 합을 빼면 빠진 수가 나온다
        # 시간 복잡도: O(n)
        n = len(nums)
        unique_sum = sum(set(nums))
        return [sum(nums) - unique_sum, n * (n + 1) // 2 - unique_sum]
