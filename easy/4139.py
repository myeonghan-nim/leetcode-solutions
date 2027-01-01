class Solution:
    def longestGoodSubsequence(self, nums: List[int]) -> int:
        # 조건은 값이 아니라 인덱스의 차이에만 걸려 있다. 가장 작은 소수가 2이므로 0, 2, 4, ...처럼 두 칸씩 건너뛰며 고를 때 가장 길다
        # 시간 복잡도: O(1)
        return (len(nums) + 1) // 2
