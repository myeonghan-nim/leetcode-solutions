class Solution:
    def minOperations(self, nums: List[int]) -> int:
        # 배열 전체를 고르면 한 번에 모두 같은 값이 된다. 그래서 이미 모두 같으면 0번, 아니면 1번이다
        # 시간 복잡도: O(n)
        return 0 if len(set(nums)) == 1 else 1
