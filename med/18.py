class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # 정렬한 뒤 앞의 두 수를 고정하고 나머지 두 수를 양 끝 포인터로 찾는다. 각 자리에서 직전과 같은 값을 건너뛰면 같은 조합이 두 번 나오지 않는다
        # 시간 복잡도: O(n^3)
        nums.sort()
        n = len(nums)
        result = []
        for a in range(n - 3):
            if a > 0 and nums[a] == nums[a - 1]:
                continue
            for b in range(a + 1, n - 2):
                if b > a + 1 and nums[b] == nums[b - 1]:
                    continue
                left, right = b + 1, n - 1
                while left < right:
                    total = nums[a] + nums[b] + nums[left] + nums[right]
                    if total < target:
                        left += 1
                    elif total > target:
                        right -= 1
                    else:
                        result.append([nums[a], nums[b], nums[left], nums[right]])
                        left += 1
                        right -= 1
                        # 왼쪽만 새 값으로 옮겨도 충분하다. 오른쪽이 같은 값이면 합이 target을 넘어 알아서 줄어든다
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
        return result
