class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        # 앞의 k글자만 잘라 뒤집고 나머지를 그대로 이어 붙인다
        # 시간 복잡도: O(n)
        return s[:k][::-1] + s[k:]
