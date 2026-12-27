class Solution:
    def unequalTriplets(self, nums: List[int]) -> int:
        # 인덱스 순서와 상관없이 서로 다른 세 값을 고르는 경우의 수와 같다. 같은 값끼리 묶어 차례로 보며, 앞선 묶음들에서 하나, 이 묶음에서 하나, 남은 묶음들에서 하나를 고르는 경우를 더한다
        # 시간 복잡도: O(n)
        triplets = 0
        before = 0
        for count in Counter(nums).values():
            after = len(nums) - before - count
            triplets += before * count * after
            before += count
        return triplets
