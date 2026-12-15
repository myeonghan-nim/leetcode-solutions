class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        # s가 반복으로 만들어졌다면 s + s의 첫 글자와 끝 글자를 뗀 문자열 안에서도 s가 보인다. 반대로 그 안에서 s가 보이면 s는 자기 자신을 한 칸 이상 돌린 것과 같아 반복 패턴이 된다
        # 시간 복잡도: O(n)
        return s in (s + s)[1:-1]
