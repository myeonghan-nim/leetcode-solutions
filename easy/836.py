class Solution:
    def isRectangleOverlap(self, rec1: List[int], rec2: List[int]) -> bool:
        # 두 직사각형이 겹치려면 x 구간끼리, y 구간끼리 모두 넓이가 생길 만큼 겹쳐야 한다
        # 시간 복잡도: O(1)
        return min(rec1[2], rec2[2]) > max(rec1[0], rec2[0]) and min(rec1[3], rec2[3]) > max(rec1[1], rec2[1])
