class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        # 대소문자 짝이 없는 글자는 어떤 nice한 부분 문자열에도 들어갈 수 없으므로, 그 글자를 기준으로 양쪽을 나눠 각각 다시 찾는다
        # 시간 복잡도: O(n²)
        chars = set(s)
        for i, ch in enumerate(s):
            if ch.swapcase() not in chars:
                left = self.longestNiceSubstring(s[:i])
                right = self.longestNiceSubstring(s[i + 1 :])
                # 길이가 같으면 먼저 나오는 왼쪽을 고른다
                return left if len(left) >= len(right) else right
        return s
