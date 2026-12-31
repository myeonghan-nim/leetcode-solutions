class Solution:
    def clearDigits(self, s: str) -> str:
        # 글자를 스택에 쌓다가 숫자를 만나면 맨 위 글자를 꺼낸다. 스택의 맨 위가 그 숫자의 왼쪽에서 가장 가까운 글자다
        # 시간 복잡도: O(n)
        stack = []
        for char in s:
            if char.isdigit():
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)
