class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        # 5리터를 쓸 때마다 1리터를 돌려받으므로, 처음 5리터 뒤로는 4리터가 줄 때마다 한 번씩 받는다. 받는 횟수는 (mainTank - 1) // 4와 보조 탱크의 양 중 작은 쪽이다
        # 시간 복잡도: O(1)
        return (mainTank + min(additionalTank, (mainTank - 1) // 4)) * 10
