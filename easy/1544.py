class Solution:
    def makeGood(self, s: str) -> str:
        # 스택에 글자를 쌓다가 맨 위 글자와 대소문자만 다른 같은 글자가 오면 둘 다 없앤다
        # 시간 복잡도: O(n)
        stack = []
        for char in s:
            if stack and stack[-1] != char and stack[-1].lower() == char.lower():
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)
