class Solution:
    def countPairs(self, nums: List[int], k: int) -> int:
        # 모든 쌍 (i, j)를 직접 확인해, 값이 같고 인덱스의 곱이 k로 나누어떨어지는 쌍을 센다
        # 시간 복잡도: O(n²)
        n = len(nums)
        return sum(nums[i] == nums[j] and i * j % k == 0 for i in range(n) for j in range(i + 1, n))
