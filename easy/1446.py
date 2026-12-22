class Solution:
    def maxPower(self, s: str) -> int:
        # 같은 글자가 이어지는 동안 길이를 늘리고 글자가 바뀌면 1로 되돌리며 가장 긴 길이를 남긴다
        # 시간 복잡도: O(n)
        best = run = 1
        for prev, char in zip(s, s[1:]):
            run = run + 1 if prev == char else 1
            best = max(best, run)
        return best
