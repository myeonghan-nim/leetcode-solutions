class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        # 값마다 나온 횟수를 2로 나눈 몫이 그 값으로 만드는 쌍의 수이고, 전체 개수에서 쌍에 쓰인 개수를 빼면 남는 수의 개수다
        # 시간 복잡도: O(n)
        pairs = sum(count // 2 for count in Counter(nums).values())
        return [pairs, len(nums) - 2 * pairs]
