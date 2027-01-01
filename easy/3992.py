class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        # y를 모두 맨 앞에, x를 모두 맨 뒤에 모으고 나머지 글자는 그 사이에 둔다
        # 시간 복잡도: O(n)
        others = s.replace(x, "").replace(y, "")
        return y * s.count(y) + others + x * s.count(x)
