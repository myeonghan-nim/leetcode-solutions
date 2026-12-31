class Solution:
    def triangleType(self, nums: List[int]) -> str:
        # 정렬해 두면 짧은 두 변의 합이 가장 긴 변보다 큰지만 보면 삼각형인지 알 수 있고, 양 끝이 같으면 세 변이 모두 같다
        # 시간 복잡도: O(1)
        a, b, c = sorted(nums)
        if a + b <= c:
            return "none"
        if a == c:
            return "equilateral"
        if a == b or b == c:
            return "isosceles"
        return "scalene"
