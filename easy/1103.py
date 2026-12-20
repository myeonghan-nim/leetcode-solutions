class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> List[int]:
        # 사탕을 1개, 2개, 3개처럼 하나씩 늘려 차례로 나눠 주고, 남은 사탕이 모자라면 남은 만큼만 준다
        # 시간 복잡도: O(√candies + num_people)
        result = [0] * num_people
        give = 1
        while candies > 0:
            result[(give - 1) % num_people] += min(give, candies)
            candies -= give
            give += 1
        return result
