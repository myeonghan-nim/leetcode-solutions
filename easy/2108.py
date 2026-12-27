class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        # 뒤집어도 같은 첫 단어를 찾고, 없으면 next의 기본값인 빈 문자열을 돌려준다. L은 모든 단어 길이의 합이다
        # 시간 복잡도: O(L)
        return next((word for word in words if word == word[::-1]), "")
