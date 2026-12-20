class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        # 왼쪽부터 양옆이 비어 있는 빈 칸에 바로 심는 것이 가장 많이 심는 방법이므로, 심을 수 있는 칸을 세어 n과 비교한다
        # 시간 복잡도: O(n)
        planted = 0
        prev = 0
        for i, plot in enumerate(flowerbed):
            next_plot = flowerbed[i + 1] if i + 1 < len(flowerbed) else 0
            if plot == 0 and prev == 0 and next_plot == 0:
                planted += 1
                # 입력을 바꾸지 않으려고 방금 심은 꽃은 prev로만 기억한다
                prev = 1
            else:
                prev = plot
        return planted >= n
