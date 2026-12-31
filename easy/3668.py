class Solution:
    def recoverOrder(self, order: List[int], friends: List[int]) -> List[int]:
        # 친구를 집합에 담아 두고, 결승선을 통과한 순서대로 훑으며 친구만 남긴다
        # 시간 복잡도: O(n)
        friend_set = set(friends)
        return [runner for runner in order if runner in friend_set]
