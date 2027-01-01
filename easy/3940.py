class Solution:
    def limitOccurrences(self, nums: List[int], k: int) -> List[int]:
        # 남길 원소를 배열 앞쪽에 덮어쓴다. 정렬되어 있으므로 남긴 원소 중 뒤에서 k번째가 지금 값과 같으면 이미 k개를 채운 것이라 건너뛴다
        # 시간 복잡도: O(n)
        write = 0
        for num in nums:
            if write < k or nums[write - k] != num:
                nums[write] = num
                write += 1
        return nums[:write]
