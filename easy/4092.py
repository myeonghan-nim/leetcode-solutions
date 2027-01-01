class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        # 두 수의 1인 비트 수를 세어 지문의 식에 그대로 넣는다. a는 1 이상이라 0으로 나눌 일은 없다
        # 시간 복잡도: O(1)
        s1, s2 = a.bit_count(), b.bit_count()
        return s1 * s2 if s1 >= s2 else s2 // s1
