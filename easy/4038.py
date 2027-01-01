class Solution:
    def countSpecialIntegers(self, nums: List[int]) -> int:
        # 앞 원소와 값이 다른 자리마다 새 묶음이 시작된다. 값마다 묶음이 시작된 횟수를 세어 한 번뿐인 값의 수를 구한다
        # 시간 복잡도: O(n)
        block_counts = Counter(num for i, num in enumerate(nums) if i == 0 or nums[i - 1] != num)
        return sum(count == 1 for count in block_counts.values())
