class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        # 'L'과 'R'은 서로 상쇄되어 개수의 차이만큼만 남고, '_'는 모두 그 남은 방향으로 보태면 가장 멀리 간다
        # 시간 복잡도: O(n)
        return abs(moves.count("L") - moves.count("R")) + moves.count("_")
