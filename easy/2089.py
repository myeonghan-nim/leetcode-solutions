class Solution:
    def targetIndices(self, nums: List[int], target: int) -> List[int]:
        # 정렬하면 target은 자기보다 작은 값들 바로 뒤에 모이므로, 작은 값의 수와 target의 수만 세면 인덱스 구간이 정해진다
        # 시간 복잡도: O(n)
        smaller = sum(num < target for num in nums)
        return list(range(smaller, smaller + nums.count(target)))
