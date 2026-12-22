class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        # 최솟값과 최댓값으로 공차를 정하면 있어야 할 수들이 정해지므로, 배열에 든 수의 집합이 그것과 같은지 본다
        # 시간 복잡도: O(n)
        low, high = min(arr), max(arr)
        step, remainder = divmod(high - low, len(arr) - 1)
        return remainder == 0 and set(arr) == {low + i * step for i in range(len(arr))}
