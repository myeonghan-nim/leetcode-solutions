class Solution:
    def minOperations(self, logs: list[str]) -> int:
        # 깊이를 세며 "../"는 0 아래로 내려가지 않게 한 칸 올라가고, "./"는 그대로 두고, 나머지는 한 칸 내려간다
        # 시간 복잡도: O(n)
        depth = 0
        for log in logs:
            if log == "../":
                depth = max(depth - 1, 0)
            elif log != "./":
                depth += 1
        return depth
