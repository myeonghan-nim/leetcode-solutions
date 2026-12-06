class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        # 뒤에서부터 처음으로 값이 내려가는 자리(pivot)를 찾는다. 그 뒤쪽은 내림차순이라 더 키울 수 없으므로, pivot을 뒤쪽에서 자기보다 큰 값 중 가장 작은 값과 바꾸고 뒤쪽을 뒤집어 가장 작게 만든다
        # 시간 복잡도: O(n)
        pivot = len(nums) - 2
        while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
            pivot -= 1

        if pivot >= 0:
            # 뒤쪽이 내림차순이므로 뒤에서부터 처음 만나는 더 큰 값이 곧 그중 가장 작은 값이다
            successor = len(nums) - 1
            while nums[successor] <= nums[pivot]:
                successor -= 1
            nums[pivot], nums[successor] = nums[successor], nums[pivot]

        # pivot이 -1이면(전체가 내림차순) 배열 전체를 뒤집어 오름차순이 된다. 슬라이스는 복사본을 만들어서 추가 메모리 조건에 어긋나므로 두 포인터로 뒤집는다
        left, right = pivot + 1, len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
