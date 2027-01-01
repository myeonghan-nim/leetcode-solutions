class Solution:
    def maxDigitRange(self, nums: List[int]) -> int:
        # 수마다 가장 큰 숫자와 가장 작은 숫자의 차이를 구하고, 그 차이별로 합을 모아 차이가 가장 큰 쪽의 합을 돌려준다. d는 수의 자릿수다
        # 시간 복잡도: O(n·d)
        range_sums = defaultdict(int)
        for num in nums:
            digits = str(num)
            range_sums[int(max(digits)) - int(min(digits))] += num
        return range_sums[max(range_sums)]
