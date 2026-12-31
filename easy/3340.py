class Solution:
    def isBalanced(self, num: str) -> bool:
        # 짝수 자리와 홀수 자리의 숫자를 두 칸 간격으로 잘라 내어 각각 더한 뒤 비교한다
        # 시간 복잡도: O(n)
        return sum(map(int, num[::2])) == sum(map(int, num[1::2]))
