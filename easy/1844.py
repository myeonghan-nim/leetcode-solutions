class Solution:
    def replaceDigits(self, s: str) -> str:
        # 홀수 칸의 숫자를 바로 앞 글자의 코드값에 더해 글자로 바꾸고, 짝수 칸 글자는 그대로 둔다
        # 시간 복잡도: O(n)
        chars = list(s)
        for i in range(1, len(chars), 2):
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))
        return ''.join(chars)
