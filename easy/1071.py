class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # 두 문자열이 같은 조각의 반복이면 어느 순서로 이어 붙여도 같고, 그때 가장 긴 공통 조각의 길이는 두 길이의 최대공약수다
        # 시간 복잡도: O(n + m)
        if str1 + str2 != str2 + str1:
            return ''
        return str1[: gcd(len(str1), len(str2))]
