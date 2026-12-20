class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        # 글자를 스택에 쌓다가 '#'을 만나면 마지막 글자를 지워 최종 문자열을 만든 뒤 비교한다
        # 시간 복잡도: O(n + m)
        def build(text: str) -> List[str]:
            stack = []
            for char in text:
                if char != '#':
                    stack.append(char)
                elif stack:
                    stack.pop()
            return stack

        return build(s) == build(t)
