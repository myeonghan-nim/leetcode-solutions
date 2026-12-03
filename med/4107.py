class Solution:
    def countSuffix(self, nums: List[int], target: List[int]) -> int:
        # i번째 결과가 target과 같을 조건은 셋이다. 두 배열의 원소 구성이 같고, target의 앞 i칸이 nums의 앞 i칸과 같고, target의 나머지가 내림차순이다. 뒤의 두 조건이 각각 i의 상한과 하한이 되어 그 사이의 개수가 답이다
        # 시간 복잡도: O(n)
        if Counter(nums) != Counter(target):
            return 0

        n = len(nums)
        common = 0
        while common < n and nums[common] == target[common]:
            common += 1
        run_start = n - 1
        while run_start and target[run_start - 1] >= target[run_start]:
            run_start -= 1
        return max(min(common, n - 1) - run_start + 1, 0)
