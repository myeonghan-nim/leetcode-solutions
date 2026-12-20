class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        # zip(*strs)로 열을 하나씩 꺼내, 위에서 아래로 정렬되어 있지 않은 열의 개수를 센다
        # 시간 복잡도: O(n * m)
        return sum(any(a > b for a, b in zip(column, column[1:])) for column in zip(*strs))
