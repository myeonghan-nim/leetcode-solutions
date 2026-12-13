class Solution:
    def countBits(self, n: int) -> List[int]:
        # i의 1의 개수는 마지막 비트를 뗀 i >> 1의 개수에 마지막 비트 i & 1을 더한 값이라, 앞에서 구한 답을 재사용한다
        # 시간 복잡도: O(n)
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            ans[i] = ans[i >> 1] + (i & 1)
        return ans
