class Solution:
    def findValidElements(self, nums: List[int]) -> List[int]:
        # 왼쪽부터 훑으며 최댓값을 새로 세우는 원소를, 오른쪽부터 훑으며 또 한 번 그런 원소를 표시한다. 양 끝 원소는 비교할 대상이 없어 저절로 표시된다
        # 시간 복잡도: O(n)
        n = len(nums)
        valid = [False] * n
        for indices in (range(n), range(n - 1, -1, -1)):
            max_so_far = 0
            for i in indices:
                if nums[i] > max_so_far:
                    valid[i] = True
                    max_so_far = nums[i]
        return [num for num, is_valid in zip(nums, valid) if is_valid]
