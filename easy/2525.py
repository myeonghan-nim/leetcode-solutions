class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        # 부피가 큰지와 무거운지를 따로 판단한 뒤, 두 결과의 조합으로 분류를 고른다
        # 시간 복잡도: O(1)
        bulky = max(length, width, height) >= 10**4 or length * width * height >= 10**9
        heavy = mass >= 100
        if bulky and heavy:
            return "Both"
        if bulky:
            return "Bulky"
        if heavy:
            return "Heavy"
        return "Neither"
