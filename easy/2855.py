class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        # 정렬된 배열을 돌린 것이라면 값이 내려가는 곳이 한 군데뿐이고 마지막 수가 첫 수보다 작다. 그때는 내려간 뒤쪽 부분을 앞으로 보내는 만큼만 밀면 된다
        # 시간 복잡도: O(n)
        n = len(nums)
        drops = [i for i in range(n - 1) if nums[i] > nums[i + 1]]
        if not drops:
            return 0
        if len(drops) > 1 or nums[-1] > nums[0]:
            return -1
        return n - 1 - drops[0]
