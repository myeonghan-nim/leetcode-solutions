class Solution:
    def check(self, nums: List[int]) -> bool:
        # 정렬된 배열을 회전하면, 끝과 처음을 이어 원형으로 봤을 때 다음 값이 더 작아지는 자리가 많아야 한 곳이다
        # 시간 복잡도: O(n)
        n = len(nums)
        return sum(nums[i] > nums[(i + 1) % n] for i in range(n)) <= 1
