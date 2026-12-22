class Solution:
    def checkIfExist(self, arr: list[int]) -> bool:
        # 지나온 수를 집합에 담아 두고, 새 수의 두 배나 절반이 이미 있으면 조건에 맞는 쌍이 있는 것이다
        # 시간 복잡도: O(n)
        seen = set()
        for num in arr:
            if num * 2 in seen or (num % 2 == 0 and num // 2 in seen):
                return True
            seen.add(num)
        return False
