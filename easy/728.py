class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        # 범위의 수마다 모든 자릿수가 0이 아니고 그 수를 나누어떨어지게 하는지 확인한다. d는 수의 자릿수다
        # 시간 복잡도: O((right - left) · d)
        return [num for num in range(left, right + 1) if all(digit != '0' and num % int(digit) == 0 for digit in str(num))]
