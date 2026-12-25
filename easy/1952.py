class Solution:
    def isThree(self, n: int) -> bool:
        # 약수가 정확히 3개인 수는 소수의 제곱뿐이다(약수는 1, 소수, 자기 자신). n의 제곱근이 정수이고 그 값이 소수인지 확인한다
        # 시간 복잡도: O(n^(1/4))
        root = isqrt(n)
        if root * root != n or root < 2:
            return False
        return all(root % divisor for divisor in range(2, isqrt(root) + 1))
