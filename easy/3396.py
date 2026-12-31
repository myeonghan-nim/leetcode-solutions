class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        # 앞에서만 지우므로 남는 것은 뒷부분이다. 뒤에서부터 훑다가 처음으로 겹치는 수를 만나면, 그 수까지 지우는 데 필요한 횟수가 답이다
        # 시간 복잡도: O(n)
        seen = set()
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] in seen:
                return i // 3 + 1
            seen.add(nums[i])
        return 0
