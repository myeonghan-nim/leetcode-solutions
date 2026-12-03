class Solution:
    def countSuffix(self, nums: List[int], target: List[int]) -> List[int]:
        # i번째 결과가 창과 같을 조건은 셋이다. 창의 앞 i칸이 nums의 앞 i칸과 같고(Z 배열), 창의 나머지가 내림차순이고(내림차순 구간의 시작점), 창과 nums의 원소 구성이 같다(개수 차이). 앞의 두 조건이 i의 범위를 정한다
        # 시간 복잡도: O(n + m)
        n, m = len(nums), len(target)

        combined = nums + [0] + target  # 값이 1 이상이라 0은 어디와도 맞지 않아, 일치 길이가 n을 넘지 못하게 막는다
        z = [0] * len(combined)
        left = right = 0
        for i in range(1, len(combined)):
            if i < right:
                z[i] = min(right - i, z[i - left])
            while i + z[i] < len(combined) and combined[z[i]] == combined[i + z[i]]:
                z[i] += 1
            if i + z[i] > right:
                left, right = i, i + z[i]

        balance = Counter()  # balance[v] = (창 안의 v 개수) - (nums 안의 v 개수)
        for num in nums:
            balance[num] -= 1
        unbalanced = len(balance)

        answer = [0] * (m - n + 1)
        run_start = 0  # 지금 칸에서 끝나는 가장 긴 내림차순 구간의 시작 인덱스
        for end, value in enumerate(target):
            if end and target[end - 1] < value:
                run_start = end
            changes = [(value, 1)]
            if end >= n:
                changes.append((target[end - n], -1))
            for changed, delta in changes:
                unbalanced += balance[changed] == 0
                balance[changed] += delta
                unbalanced -= balance[changed] == 0

            start = end - n + 1
            if start >= 0 and unbalanced == 0:
                longest_prefix = min(z[n + 1 + start], n - 1)
                shortest_prefix = max(run_start - start, 0)
                answer[start] = max(longest_prefix - shortest_prefix + 1, 0)
        return answer
