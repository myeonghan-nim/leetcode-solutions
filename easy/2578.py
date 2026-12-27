class Solution:
    def splitNum(self, num: int) -> int:
        # 숫자를 오름차순으로 정렬해 두 수에 번갈아 나눠 주면, 작은 숫자일수록 높은 자리에 놓이고 두 수의 길이도 고르게 되어 합이 가장 작다. d는 num의 자릿수다
        # 시간 복잡도: O(d log d)
        digits = sorted(str(num))
        return int("".join(digits[::2])) + int("".join(digits[1::2]))
