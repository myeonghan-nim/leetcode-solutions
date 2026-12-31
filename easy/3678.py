class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        # 평균보다 큰 가장 작은 정수는 평균을 내림한 값에 1을 더한 수다. 그 수와 1 중 큰 쪽에서 시작해 배열에 없는 수가 나올 때까지 1씩 올린다
        # 시간 복잡도: O(n)
        present = set(nums)
        candidate = max(1, sum(nums) // len(nums) + 1)
        while candidate in present:
            candidate += 1
        return candidate
