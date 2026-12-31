class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        # 문자열로 바꿔 자릿수의 합을 구하고, x가 그 합으로 나누어떨어지면 합을 돌려준다
        # 시간 복잡도: O(log x)
        digit_sum = sum(map(int, str(x)))
        return digit_sum if x % digit_sum == 0 else -1
