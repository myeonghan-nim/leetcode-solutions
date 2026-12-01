class Solution:
    def myAtoi(self, s: str) -> int:
        # 앞의 공백을 건너뛰고 부호를 한 번만 읽은 뒤, 숫자가 이어지는 동안 한 자리씩 쌓는다. 마지막에 32비트 범위로 잘라 낸다
        # 시간 복잡도: O(n)
        n = len(s)
        i = 0
        while i < n and s[i] == ' ':
            i += 1
        sign = 1
        if i < n and s[i] in '+-':
            if s[i] == '-':
                sign = -1
            i += 1
        value = 0
        while i < n and '0' <= s[i] <= '9':
            value = value * 10 + ord(s[i]) - ord('0')  # int()를 쓰지 않고 문자 코드의 차이로 숫자 값을 얻는다
            i += 1
        return max(-(2**31), min(2**31 - 1, sign * value))  # 파이썬 정수는 넘치지 않으므로 다 읽은 뒤 한 번만 자르면 된다
