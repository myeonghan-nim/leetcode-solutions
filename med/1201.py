class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # x 이하의 못생긴 수 개수는 포함-배제로 바로 셀 수 있고 x가 커져도 줄지 않으므로, 개수가 n 이상이 되는 가장 작은 x를 이분 탐색으로 찾는다
        # 시간 복잡도: O(log(n * min(a, b, c)))
        ab, bc, ca = lcm(a, b), lcm(b, c), lcm(c, a)
        abc = lcm(ab, c)

        def count_ugly(x: int) -> int:
            # 하나로 나뉘는 수를 더하고, 둘로 동시에 나뉘어 두 번 센 수를 빼고, 셋 모두로 나뉘어 다 빠져 버린 수를 다시 더한다
            return x // a + x // b + x // c - x // ab - x // bc - x // ca + x // abc

        low, high = 1, n * min(a, b, c)  # 가장 작은 수의 배수만 세어도 n번째가 n * min(a, b, c)이므로 답은 이 값을 넘지 않는다
        while low < high:
            mid = (low + high) // 2
            if count_ugly(mid) >= n:
                high = mid
            else:
                low = mid + 1
        return low
