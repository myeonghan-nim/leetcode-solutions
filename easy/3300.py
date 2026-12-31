class Solution:
    def minElement(self, nums: List[int]) -> int:
        # 수마다 자릿수의 합을 구해 가장 작은 값을 고른다. M은 배열의 최댓값이다
        # 시간 복잡도: O(n log M)
        return min(sum(map(int, str(num))) for num in nums)
