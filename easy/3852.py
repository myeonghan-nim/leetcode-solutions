class Solution:
    def minDistinctFreqPair(self, nums: List[int]) -> List[int]:
        # x는 최솟값으로 정해진다. 최솟값과 횟수가 다른 값이 하나도 없다면 모든 값의 횟수가 같아서, x를 바꿔도 짝을 찾을 수 없기 때문이다
        # 시간 복잡도: O(n)
        counts = Counter(nums)
        x = min(counts)
        y = min((num for num, count in counts.items() if count != counts[x]), default=-1)
        return [x, y] if y != -1 else [-1, -1]
