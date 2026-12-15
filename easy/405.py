class Solution:
    def toHex(self, num: int) -> str:
        # 음수는 하위 32비트만 남기면 2의 보수 표현과 같은 양수가 된다. 그 수의 아래 4비트씩 떼어 16진수 글자로 바꾸고 뒤집는다
        # 시간 복잡도: O(1)
        if num == 0:
            return '0'
        digits = '0123456789abcdef'
        remaining = num & 0xFFFFFFFF
        result = []
        while remaining:
            result.append(digits[remaining & 0xF])
            remaining >>= 4
        return ''.join(reversed(result))
