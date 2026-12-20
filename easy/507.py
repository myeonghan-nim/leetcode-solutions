class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        # 약수는 √num 이하의 d와 num // d로 짝지어지므로 √num까지만 확인하며 자기 자신을 뺀 약수의 합을 구한다
        # 시간 복잡도: O(√n)
        if num == 1:
            return False

        total = 1
        for d in range(2, isqrt(num) + 1):
            if num % d == 0:
                total += d
                if d != num // d:
                    total += num // d
        return total == num
