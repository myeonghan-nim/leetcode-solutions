class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        # 지금 수에서 끝나는 조건에 맞는 부분 배열의 길이를 이어 간다. threshold를 넘으면 끊고, 앞의 수와 홀짝이 다르면 한 칸 늘린다
        # 시간 복잡도: O(n)
        longest = length = 0
        for i, num in enumerate(nums):
            if num > threshold:
                length = 0
            elif length and num % 2 != nums[i - 1] % 2:
                length += 1
            else:
                # 이어 붙일 수 없으면 짝수일 때만 여기서 새로 시작한다
                length = 1 if num % 2 == 0 else 0
            longest = max(longest, length)
        return longest
