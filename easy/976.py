class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        # 내림차순으로 정렬해 이웃한 세 변을 보면, 가장 긴 변이 나머지 둘의 합보다 작은 첫 조합이 둘레가 가장 큰 삼각형이다
        # 시간 복잡도: O(n log n)
        nums.sort(reverse=True)
        for i in range(len(nums) - 2):
            if nums[i] < nums[i + 1] + nums[i + 2]:
                return nums[i] + nums[i + 1] + nums[i + 2]
        return 0
