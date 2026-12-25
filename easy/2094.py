class Solution:
    def findEvenNumbers(self, digits: List[int]) -> List[int]:
        # 가능한 답은 100부터 998까지의 짝수 450개뿐이다. 수마다 필요한 숫자의 개수가 digits에 있는 개수를 넘지 않는지 확인하면 결과가 정렬된 채로 모인다
        # 시간 복잡도: O(n)
        available = Counter(digits)
        result = []
        for number in range(100, 1000, 2):
            needed = Counter(map(int, str(number)))
            if all(available[digit] >= count for digit, count in needed.items()):
                result.append(number)
        return result
