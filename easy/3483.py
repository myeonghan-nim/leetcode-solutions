class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        # 세 자리 짝수 450개를 하나씩 보며, 필요한 숫자가 digits에 그 개수만큼 있는지 확인한다. 수마다 한 번씩만 보므로 중복을 걱정하지 않아도 된다
        # 시간 복잡도: O(n)
        available = Counter(map(str, digits))
        return sum(Counter(str(num)) <= available for num in range(100, 1000, 2))
