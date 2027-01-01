class Solution:
    def reverseByType(self, s: str) -> str:
        # 영문자와 특수 문자를 따로 모아 둔다. 다시 앞에서부터 훑으며 같은 종류의 목록 끝에서 하나씩 꺼내면 종류별로 뒤집힌다
        # 시간 복잡도: O(n)
        letters = [char for char in s if char.isalpha()]
        specials = [char for char in s if not char.isalpha()]
        return "".join(letters.pop() if char.isalpha() else specials.pop() for char in s)
