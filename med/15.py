class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 정렬한 뒤 가장 작은 수를 하나 고정하고, 나머지 두 수는 양 끝에서 좁혀 오는 투 포인터로 찾는다. 같은 값은 건너뛰어 중복 삼중쌍을 막는다
        # 시간 복잡도: O(n^2)
        nums.sort()
        n = len(nums)
        result = []
        for i in range(n - 2):
            if nums[i] > 0:  # 가장 작은 수가 양수면 세 수의 합이 0이 될 수 없다
                break
            if i > 0 and nums[i] == nums[i - 1]:  # 같은 값을 첫 수로 다시 쓰면 같은 삼중쌍이 또 나온다
                continue
            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:  # 둘째 수가 같으면 셋째 수도 정해지므로 건너뛴다
                        left += 1
        return result
