class Solution:
    def canReach(self, start: List[int], target: List[int]) -> bool:
        # 나이트는 한 번 움직일 때마다 칸의 색이 바뀌고 8 x 8 판에서는 어느 칸이든 갈 수 있다. 그래서 두 칸의 색이 같은지, 즉 좌표 합의 홀짝이 같은지만 보면 된다
        # 시간 복잡도: O(1)
        return sum(start) % 2 == sum(target) % 2
