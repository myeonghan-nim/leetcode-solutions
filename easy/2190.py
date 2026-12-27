class Solution:
    def mostFrequent(self, nums: List[int], key: int) -> int:
        # 이웃한 두 수를 차례로 보며 앞의 수가 key일 때 뒤의 수를 세고, 가장 많이 나온 수를 고른다
        # 시간 복잡도: O(n)
        follower_counts = Counter(follower for num, follower in zip(nums, nums[1:]) if num == key)
        return max(follower_counts, key=follower_counts.get)
