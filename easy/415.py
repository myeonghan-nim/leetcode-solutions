class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        # 손으로 덧셈하듯 두 수의 끝자리부터 한 자리씩 더하고 올림을 다음 자리로 넘긴다. 자리 숫자는 문자 코드에서 '0'의 코드를 빼서 얻는다
        # 시간 복잡도: O(max(n, m))
        i, j = len(num1) - 1, len(num2) - 1
        carry = 0
        digits = []
        while i >= 0 or j >= 0 or carry:
            if i >= 0:
                carry += ord(num1[i]) - ord('0')
                i -= 1
            if j >= 0:
                carry += ord(num2[j]) - ord('0')
                j -= 1
            carry, digit = divmod(carry, 10)
            digits.append(chr(ord('0') + digit))
        return ''.join(reversed(digits))
