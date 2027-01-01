class Solution:
    def trimTrailingVowels(self, s: str) -> str:
        # rstrip에 여러 글자를 넘기면 그중 어느 글자든 끝에서 이어지는 만큼 모두 지운다
        # 시간 복잡도: O(n)
        return s.rstrip("aeiou")
