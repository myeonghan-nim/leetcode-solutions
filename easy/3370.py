class Solution:
    def smallestNumber(self, n: int) -> int:
        # n과 비트 수가 같으면서 모든 비트가 1인 수가 답이다. 2의 거듭제곱에서 1을 빼면 아래 비트가 모두 1이 된다
        # 시간 복잡도: O(1)
        return (1 << n.bit_length()) - 1
