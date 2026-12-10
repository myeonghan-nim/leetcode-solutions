class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        # 값마다 현재 인덱스를 기억해 두면, 바꿀 값의 위치를 바로 찾아 덮어쓰고 새 값에 그 인덱스를 넘겨줄 수 있다
        # 시간 복잡도: O(n + m)
        index_of = {num: i for i, num in enumerate(nums)}
        for old, new in operations:
            i = index_of.pop(old)
            nums[i] = new
            index_of[new] = i
        return nums
