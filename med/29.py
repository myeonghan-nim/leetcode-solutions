class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        # 절댓값끼리 나누는 이진 긴 나눗셈이다. 제수를 shift칸 왼쪽으로 민 값을 큰 자리부터 빼 보고, 뺄 수 있으면 몫의 그 비트를 켠다. 곱셈과 나눗셈은 시프트로 대신한다. n은 |dividend|이며, 32비트 정수라서 반복은 항상 32번이다
        # 시간 복잡도: O(log n)
        negative = (dividend < 0) != (divisor < 0)
        remainder, magnitude = abs(dividend), abs(divisor)

        quotient = 0
        for shift in range(31, -1, -1):
            if remainder >> shift >= magnitude:
                remainder -= magnitude << shift
                quotient |= 1 << shift

        if negative:
            return -quotient
        return min(quotient, (1 << 31) - 1)  # 범위를 넘는 경우는 -2^31 / -1 = 2^31 하나뿐이다
