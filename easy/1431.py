class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        # 추가 사탕을 모두 받았을 때 지금의 최댓값 이상이 되는지 아이마다 확인한다
        # 시간 복잡도: O(n)
        most = max(candies)
        return [candy + extraCandies >= most for candy in candies]
