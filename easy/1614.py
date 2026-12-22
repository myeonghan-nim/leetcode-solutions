class Solution:
    def maxDepth(self, s: str) -> int:
        # 여는 괄호에서 깊이를 올리고 닫는 괄호에서 내리며 가장 깊었던 값을 남긴다
        # 시간 복잡도: O(n)
        depth = deepest = 0
        for char in s:
            if char == "(":
                depth += 1
                deepest = max(deepest, depth)
            elif char == ")":
                depth -= 1
        return deepest
