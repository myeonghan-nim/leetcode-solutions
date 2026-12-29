class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        # 모든 쌍을 살펴 조건에 맞는 쌍의 XOR 중 최댓값을 고른다. 같은 수를 두 번 고른 쌍은 늘 조건에 맞으므로 후보가 비지 않는다
        # 시간 복잡도: O(n²)
        return max(x ^ y for x in nums for y in nums if abs(x - y) <= min(x, y))
