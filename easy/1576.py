class Solution:
    def modifyString(self, s: str) -> str:
        # '?'마다 a, b, c 중 양옆 글자와 다른 것을 고른다. 이웃은 둘뿐이라 셋 중 하나는 반드시 남는다
        # 시간 복잡도: O(n)
        chars = list(s)
        for i, char in enumerate(chars):
            if char != "?":
                continue
            left = chars[i - 1] if i > 0 else ""
            right = chars[i + 1] if i + 1 < len(chars) else ""
            chars[i] = next(candidate for candidate in "abc" if candidate not in (left, right))
        return "".join(chars)
