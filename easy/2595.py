class Solution:
    def evenOddBit(self, n: int) -> List[int]:
        # 가장 낮은 비트부터 하나씩 떼어 내며, 짝수 자리와 홀수 자리를 번갈아 가리키는 index 쪽에 그 비트를 더한다
        # 시간 복잡도: O(log n)
        result = [0, 0]
        index = 0
        while n:
            result[index] += n & 1
            index ^= 1
            n >>= 1
        return result
