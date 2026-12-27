class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        # 값마다 나온 횟수가 모두 짝수여야 같은 값끼리 둘씩 짝지을 수 있다
        # 시간 복잡도: O(n)
        return all(count % 2 == 0 for count in Counter(nums).values())
