class Solution:
    def countDigits(self, num: int) -> int:
        # 자리마다 그 숫자로 num이 나누어떨어지는지 확인해 센다. num에는 0이 없어 0으로 나누는 일은 없다
        # 시간 복잡도: O(log num)
        return sum(num % int(digit) == 0 for digit in str(num))
