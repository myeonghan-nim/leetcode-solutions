class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        # 네 가지 연산 모두 가운데 글자가 부호이므로, 가운데 글자가 '+'면 1을 더하고 아니면 1을 뺀다
        # 시간 복잡도: O(n)
        return sum(1 if operation[1] == "+" else -1 for operation in operations)
