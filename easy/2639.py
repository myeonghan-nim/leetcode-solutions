class Solution:
    def findColumnWidth(self, grid: List[List[int]]) -> List[int]:
        # zip(*grid)로 열을 하나씩 꺼내고, 각 수를 문자열로 바꾼 길이의 최댓값을 구한다. 음수는 부호까지 길이에 들어간다
        # 시간 복잡도: O(m·n)
        return [max(len(str(value)) for value in column) for column in zip(*grid)]
