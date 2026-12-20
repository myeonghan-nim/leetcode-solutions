class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        # 괄호의 깊이를 세며, 바깥 괄호인 깊이 0에서 여는 괄호와 깊이 0으로 돌아오며 닫는 괄호만 빼고 남긴다
        # 시간 복잡도: O(n)
        result = []
        depth = 0
        for char in s:
            if char == '(':
                if depth:
                    result.append(char)
                depth += 1
            else:
                depth -= 1
                if depth:
                    result.append(char)
        return ''.join(result)
