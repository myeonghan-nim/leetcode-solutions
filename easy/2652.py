class Solution:
    def sumOfMultiples(self, n: int) -> int:
        # 3, 5, 7의 배수 합을 등차수열 합 공식으로 구해 더하고, 두 번 더해진 15, 21, 35의 배수를 뺀 뒤, 그러면서 모두 빠져 버린 105의 배수를 다시 더한다
        # 시간 복잡도: O(1)
        def multiple_sum(divisor: int) -> int:
            count = n // divisor
            return divisor * count * (count + 1) // 2

        return multiple_sum(3) + multiple_sum(5) + multiple_sum(7) - multiple_sum(15) - multiple_sum(21) - multiple_sum(35) + multiple_sum(105)
