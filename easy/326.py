class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        # 3은 소수라서 32비트 범위의 가장 큰 3의 거듭제곱 3^19의 약수는 3의 거듭제곱뿐이다
        # 시간 복잡도: O(1)
        return n > 0 and 3**19 % n == 0
