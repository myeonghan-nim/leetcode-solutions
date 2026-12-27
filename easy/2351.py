class Solution:
    def repeatedCharacter(self, s: str) -> str:
        # 본 글자를 집합에 담아 가다가, 이미 들어 있는 글자를 처음 만나면 그 글자가 답이다
        # 시간 복잡도: O(n)
        seen = set()
        for char in s:
            if char in seen:
                return char
            seen.add(char)
