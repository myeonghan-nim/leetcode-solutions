class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        # 보석 종류를 집합에 담아 두고 가진 돌마다 보석인지 확인한다
        # 시간 복잡도: O(j + s)
        jewel_set = set(jewels)
        return sum(stone in jewel_set for stone in stones)
