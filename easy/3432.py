class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        # 두 합의 차이는 전체 합에서 한쪽 합의 두 배를 뺀 값이라, 어디서 나눠도 홀짝이 전체 합과 같다. 전체 합이 짝수면 나누는 자리 n-1곳이 모두 답이다
        # 시간 복잡도: O(n)
        return len(nums) - 1 if sum(nums) % 2 == 0 else 0
