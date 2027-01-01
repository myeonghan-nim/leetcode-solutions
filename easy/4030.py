class Solution:
    def isPalindromic(self, s: str) -> bool:
        # 글자마다 코드값을 앞쪽 0까지 채운 8자리 이진수로 바꿔 이어 붙이고, 뒤집은 것과 같은지 비교한다
        # 시간 복잡도: O(n)
        bits = "".join(f"{ord(char):08b}" for char in s)
        return bits == bits[::-1]
