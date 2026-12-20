class Solution:
    def constructRectangle(self, area: int) -> List[int]:
        # 너비는 √area를 넘을 수 없으므로 √area부터 내려가며 처음 나누어떨어지는 값이 차이가 가장 작은 너비다
        # 시간 복잡도: O(√n)
        width = math.isqrt(area)
        while area % width:
            width -= 1
        return [area // width, width]
