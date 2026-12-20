class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # 유효한 점수를 스택에 쌓고, "+", "D", "C"는 스택 맨 위의 점수로 처리한다
        # 시간 복잡도: O(n)
        scores = []
        for operation in operations:
            if operation == '+':
                scores.append(scores[-1] + scores[-2])
            elif operation == 'D':
                scores.append(scores[-1] * 2)
            elif operation == 'C':
                scores.pop()
            else:
                scores.append(int(operation))
        return sum(scores)
