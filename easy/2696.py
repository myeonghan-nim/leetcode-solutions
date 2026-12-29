class Solution:
    def minLength(self, s: str) -> int:
        # 글자를 스택에 쌓다가 맨 위 글자와 지금 글자가 "AB"나 "CD"를 이루면 맨 위를 꺼낸다. 지운 뒤 새로 맞닿는 글자도 스택 맨 위에 있어 이어서 지워진다
        # 시간 복잡도: O(n)
        stack = []
        for char in s:
            if stack and stack[-1] + char in ("AB", "CD"):
                stack.pop()
            else:
                stack.append(char)
        return len(stack)
