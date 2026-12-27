class Solution:
    def findClosestNumber(self, nums: List[int]) -> int:
        # 절댓값이 가장 작은 수를 고르되, 절댓값이 같으면 큰 수가 이기도록 (절댓값, -값) 쌍이 가장 작은 수를 찾는다
        # 시간 복잡도: O(n)
        return min(nums, key=lambda num: (abs(num), -num))
