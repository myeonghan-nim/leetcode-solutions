class ParkingSystem:
    # 크기별로 남은 자리 수를 carType으로 바로 찾도록 리스트에 담아 두고, 자리가 있을 때만 하나 줄인다
    # 시간 복잡도: 모든 연산 O(1)

    def __init__(self, big: int, medium: int, small: int):
        self.slots = [0, big, medium, small]

    def addCar(self, carType: int) -> bool:
        if self.slots[carType] == 0:
            return False
        self.slots[carType] -= 1
        return True
