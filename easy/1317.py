class Solution:
    def getNoZeroIntegers(self, n: int) -> list[int]:
        # a를 1부터 올리며 a와 n - a 어디에도 0이 없는 첫 쌍을 돌려준다
        # 시간 복잡도: O(n log n)
        for a in range(1, n):
            if "0" not in f"{a}{n - a}":
                return [a, n - a]
