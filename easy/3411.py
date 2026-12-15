class Solution:
    def maxLength(self, nums: List[int]) -> int:
        # 길이 2는 항상 성립하고, 길이 3 이상은 원소끼리 모두 서로소여야 곱 = lcm × gcd가 된다. 최소 소인수 체로 소인수를 구해, 같은 소인수가 창 안에 두 번 나오지 않게 슬라이딩 윈도우를 민다. M은 최댓값이다
        # 시간 복잡도: O(M log log M + n log M)
        maximum = max(nums)

        spf = list(range(maximum + 1))

        for p in range(2, isqrt(maximum) + 1):
            if spf[p] == p:
                for multiple in range(p * p, maximum + 1, p):
                    if spf[multiple] == multiple:
                        spf[multiple] = p

        last = {}
        left = 0
        answer = 2

        for right, value in enumerate(nums):
            x = value

            while x > 1:
                p = spf[x]

                left = max(left, last.get(p, -1) + 1)
                last[p] = right

                while x % p == 0:
                    x //= p

            answer = max(answer, right - left + 1)

        return answer
