class Solution:
    def numberOfCuts(self, n: int) -> int:
        # 한 조각이면 자를 필요가 없다. 짝수면 지름 하나가 경계 두 개를 만들어 n // 2번이면 되고, 홀수면 반지름을 n번 그어야 한다
        # 시간 복잡도: O(1)
        if n == 1:
            return 0
        return n // 2 if n % 2 == 0 else n
