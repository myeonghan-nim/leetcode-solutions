class Solution:
    def distinctAverages(self, nums: List[int]) -> int:
        # 정렬하면 매번 지우는 최솟값과 최댓값이 양 끝에서부터 차례로 짝지어진다. 평균이 다르면 합도 다르므로 나누지 않고 합의 종류를 센다
        # 시간 복잡도: O(n log n)
        nums.sort()
        return len({nums[i] + nums[-1 - i] for i in range(len(nums) // 2)})
