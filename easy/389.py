class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        # t는 s의 글자를 모두 가지고 한 글자만 더 있으므로, 두 문자열의 문자 코드 합을 빼면 추가된 글자의 코드만 남는다
        # 시간 복잡도: O(n)
        return chr(sum(map(ord, t)) - sum(map(ord, s)))
