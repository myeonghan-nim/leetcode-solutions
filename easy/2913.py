class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        # 시작점을 정하고 끝점을 한 칸씩 늘리며 집합에 담으면, 집합의 크기가 그 부분 배열의 서로 다른 값의 수다
        # 시간 복잡도: O(n²)
        n = len(nums)
        total = 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                seen.add(nums[j])
                total += len(seen) ** 2
        return total
