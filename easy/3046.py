class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        # 같은 값이 세 번 이상 나오면 두 배열 중 한쪽에 둘이 들어가게 되고, 두 번 이하면 하나씩 나눠 담을 수 있다
        # 시간 복잡도: O(n)
        return max(Counter(nums).values()) <= 2
