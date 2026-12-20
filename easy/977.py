class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # 제곱이 가장 큰 수는 늘 양 끝 중 하나이므로, 양 끝에서 좁혀 오며 큰 제곱을 결과의 뒤부터 채운다
        # 시간 복잡도: O(n)
        n = len(nums)
        result = [0] * n
        left, right = 0, n - 1
        for position in range(n - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                result[position] = nums[left] ** 2
                left += 1
            else:
                result[position] = nums[right] ** 2
                right -= 1
        return result
