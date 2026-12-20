class Solution:
    def removeDuplicates(self, s: str) -> str:
        # 글자를 스택에 쌓다가 맨 위와 같은 글자가 오면 둘을 함께 지운다
        # 시간 복잡도: O(n)
        stack = []
        for char in s:
            if stack and stack[-1] == char:
                stack.pop()
            else:
                stack.append(char)
        return ''.join(stack)
