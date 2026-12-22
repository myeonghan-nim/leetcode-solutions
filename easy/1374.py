class Solution:
    def generateTheString(self, n: int) -> str:
        # n이 홀수면 한 글자를 n번 쓰고, 짝수면 한 글자를 n - 1번 쓴 뒤 다른 글자를 하나 붙여 둘 다 홀수 번이 되게 한다
        # 시간 복잡도: O(n)
        return "a" * n if n % 2 else "a" * (n - 1) + "b"
