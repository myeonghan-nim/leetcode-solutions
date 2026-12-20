class Solution:
    def hasGroupsSizeX(self, deck: List[int]) -> bool:
        # 모든 숫자의 개수를 같은 크기 X로 나누어야 하므로, 개수들의 최대공약수가 2 이상인지 확인한다
        # 시간 복잡도: O(n log n)
        return gcd(*Counter(deck).values()) >= 2
