class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        # 과일마다 왼쪽부터 담을 수 있는 첫 바구니를 찾는다. 쓴 바구니는 용량을 0으로 바꿔 다시 고르지 않게 한다
        # 시간 복잡도: O(n²)
        unplaced = 0
        for fruit in fruits:
            for i, capacity in enumerate(baskets):
                if capacity >= fruit:
                    baskets[i] = 0
                    break
            else:
                unplaced += 1
        return unplaced
