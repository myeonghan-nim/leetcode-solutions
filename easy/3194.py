class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        # 정렬하면 매번 꺼내는 두 수는 앞에서 i번째와 뒤에서 i번째다. 두 수의 합이 가장 작은 쌍을 찾아 마지막에 2로 나눈다
        # 시간 복잡도: O(n log n)
        nums.sort()
        return min(nums[i] + nums[-1 - i] for i in range(len(nums) // 2)) / 2
