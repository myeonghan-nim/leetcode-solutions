class Solution:
    def isSubstringPresent(self, s: str) -> bool:
        # 뒤집은 문자열의 두 글자 조각은 원래 조각을 뒤집은 것이다. 두 글자 조각을 집합에 모아 두고, 뒤집은 것도 집합에 있는 조각이 있는지 본다
        # 시간 복잡도: O(n)
        pairs = {s[i : i + 2] for i in range(len(s) - 1)}
        return any(pair[::-1] in pairs for pair in pairs)
