class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        # 전체 합을 구해 두면 오른쪽 합은 전체 합에서 왼쪽 합과 현재 값을 뺀 것이다. 왼쪽부터 보면서 두 합이 같아지는 첫 인덱스를 돌려준다
        # 시간 복잡도: O(n)
        total = sum(nums)
        left_sum = 0
        for i, num in enumerate(nums):
            if left_sum == total - left_sum - num:
                return i
            left_sum += num
        return -1
