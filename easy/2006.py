class Solution:
    def countKDifference(self, nums: List[int], k: int) -> int:
        # 값마다 나온 횟수를 세어 두고, 각 값에 대해 그보다 k만큼 큰 값의 횟수를 곱해 더한다. k가 1 이상이라 같은 쌍을 두 번 세지 않는다
        # 시간 복잡도: O(n)
        counts = Counter(nums)
        return sum(count * counts[num + k] for num, count in counts.items())
