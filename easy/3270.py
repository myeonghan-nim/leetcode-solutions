class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:
        # 세 수를 0으로 채운 네 자리 문자열로 만들어 자리마다 가장 작은 숫자를 고른다. 정수로 바꾸면 앞의 0은 저절로 사라진다
        # 시간 복잡도: O(1)
        padded = [str(num).zfill(4) for num in (num1, num2, num3)]
        return int("".join(min(digits) for digits in zip(*padded)))
