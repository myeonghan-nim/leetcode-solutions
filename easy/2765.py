class Solution:
    def alternatingSubarray(self, nums: List[int]) -> int:
        # 지금 수에서 끝나는 교대 부분 배열의 길이를 이어 간다. 길이가 홀수면 다음 차이가 +1, 짝수면 -1이어야 하고, 어긋나도 차이가 +1이면 앞의 수부터 길이 2로 다시 시작한다
        # 시간 복잡도: O(n)
        longest = -1
        length = 1
        for i in range(1, len(nums)):
            diff = nums[i] - nums[i - 1]
            expected_diff = 1 if length % 2 == 1 else -1
            if diff == expected_diff:
                length += 1
            elif diff == 1:
                length = 2
            else:
                length = 1
            if length > 1:
                longest = max(longest, length)
        return longest
