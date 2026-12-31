class Solution:
    def maxHeightOfTriangle(self, red: int, blue: int) -> int:
        # 첫 줄의 색을 두 가지로 나눠, 줄마다 색을 번갈아 쓰며 공이 모자랄 때까지 쌓아 본다. S는 공의 전체 개수다
        # 시간 복잡도: O(√S)
        def build(current: int, other: int) -> int:
            height = 0
            while current > height:
                height += 1
                current, other = other, current - height
            return height

        return max(build(red, blue), build(blue, red))
