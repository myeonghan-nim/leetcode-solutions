class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:
        # 이웃한 두 숫자를 짝지어 차이가 모두 2 이하인지 확인한다. 숫자 글자는 코드값도 차례로 이어져 있어 ord의 차이가 곧 숫자의 차이다
        # 시간 복잡도: O(n)
        return all(abs(ord(a) - ord(b)) <= 2 for a, b in zip(s, s[1:]))
