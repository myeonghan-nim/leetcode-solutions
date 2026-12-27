class Solution:
    def countElements(self, nums: List[int]) -> int:
        # 최솟값도 최댓값도 아닌 원소는 모두 자기보다 작은 값과 큰 값을 함께 가진다
        # 시간 복잡도: O(n)
        smallest, largest = min(nums), max(nums)
        return sum(smallest < num < largest for num in nums)
