class Solution:
    def maxSum(self, nums: List[int]) -> int:
        # 가장 큰 자리 숫자별로 지금까지 나온 가장 큰 수를 기억해 두고, 같은 숫자를 가진 수가 나오면 그 수와 더해 본다. d는 수의 자릿수다
        # 시간 복잡도: O(n·d)
        largest_by_digit = [0] * 10
        best = -1
        for num in nums:
            digit = int(max(str(num)))
            if largest_by_digit[digit]:
                best = max(best, largest_by_digit[digit] + num)
            largest_by_digit[digit] = max(largest_by_digit[digit], num)
        return best
