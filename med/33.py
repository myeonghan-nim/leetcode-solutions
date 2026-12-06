class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # 회전된 배열을 가운데에서 자르면 두 쪽 중 적어도 한쪽은 정렬되어 있다. 정렬된 쪽의 양 끝 값만 보면 target이 그 안에 있는지 알 수 있으므로, 있으면 그쪽으로, 없으면 반대쪽으로 범위를 절반씩 줄인다
        # 시간 복잡도: O(log n)
        left, right = 0, len(nums) - 1
        while left <= right:
            middle = (left + right) // 2
            if nums[middle] == target:
                return middle

            if nums[left] <= nums[middle]:  # 왼쪽 절반이 정렬된 경우. left == middle일 때도 여기로 와야 하므로 등호가 필요하다
                if nums[left] <= target < nums[middle]:
                    right = middle - 1
                else:
                    left = middle + 1
            elif nums[middle] < target <= nums[right]:
                left = middle + 1
            else:
                right = middle - 1
        return -1
