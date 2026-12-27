class Solution:
    def distinctIntegers(self, n: int) -> int:
        # 3 이상인 x는 x % (x - 1) == 1이므로 x가 보드에 있으면 x - 1도 올라가고, 이렇게 2까지 모두 올라간다. 1로 나눈 나머지는 항상 0이라 1은 올라가지 못하므로 답은 n - 1이다. n이 1이면 1 하나뿐이다
        # 시간 복잡도: O(1)
        return max(n - 1, 1)
