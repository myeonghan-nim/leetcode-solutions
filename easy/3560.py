class Solution:
    def minCuttingCost(self, n: int, m: int, k: int) -> int:
        # 트럭이 세 대라 k보다 긴 통나무는 많아야 하나다. 합이 같은 두 수의 곱은 차이가 클수록 작으므로 한쪽을 최대 길이 k로 자른다
        # 시간 복잡도: O(1)
        longest = max(n, m)
        return k * (longest - k) if longest > k else 0
