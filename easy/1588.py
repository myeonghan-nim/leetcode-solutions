class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        # i번째 수를 포함하는 부분 배열은 (i + 1) * (n - i)개이고 그중 길이가 홀수인 것은 절반을 올림한 개수이므로, 그 횟수만큼 곱해 더한다
        # 시간 복잡도: O(n)
        n = len(arr)
        return sum(num * (((i + 1) * (n - i) + 1) // 2) for i, num in enumerate(arr))
