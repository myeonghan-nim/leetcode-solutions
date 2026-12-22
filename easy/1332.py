class Solution:
    def removePalindromeSub(self, s: str) -> int:
        # 글자가 a와 b뿐이라 a만 모은 것과 b만 모은 것이 각각 회문 부분 수열이므로 많아야 2번이고, s가 이미 회문이면 1번이다
        # 시간 복잡도: O(n)
        return 1 if s == s[::-1] else 2
