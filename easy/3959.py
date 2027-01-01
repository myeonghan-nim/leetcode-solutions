class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        # 제곱의 합에서 자릿수의 합을 뺀 값은 자릿수마다 d * (d - 1)을 더한 값과 같다
        # 시간 복잡도: O(log n)
        return sum(d * (d - 1) for d in map(int, str(n))) >= 50
