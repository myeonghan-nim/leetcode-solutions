class Solution:
    def reverse(self, x: int) -> int:
        # 부호를 떼어 두고 절댓값의 끝자리를 하나씩 떼어 결과 뒤에 붙인다. 붙이기 전에 32비트 범위를 넘을지 먼저 확인해서, 범위를 넘는 값을 한 번도 만들지 않는다
        # 시간 복잡도: O(log |x|)
        int_max = 2**31 - 1
        sign = -1 if x < 0 else 1
        remaining = abs(x)
        result = 0
        while remaining:
            remaining, digit = divmod(remaining, 10)
            if result > (int_max - digit) // 10:  # result * 10 + digit > int_max 인지를 곱하기 전에 판별한다
                return 0
            result = result * 10 + digit
        return sign * result
