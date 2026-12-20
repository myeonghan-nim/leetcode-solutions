class Solution:
    def divisorGame(self, n: int) -> bool:
        # 짝수를 받은 쪽은 1을 빼 상대에게 홀수를 넘길 수 있고, 홀수의 약수는 모두 홀수라 홀수를 받은 쪽은 늘 짝수를 넘기게 되므로 짝수에서 시작하면 이긴다
        # 시간 복잡도: O(1)
        return n % 2 == 0
