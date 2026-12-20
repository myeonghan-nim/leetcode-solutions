class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        # 범위의 합은 (모든 부분 배열 최댓값의 합) - (모든 부분 배열 최솟값의 합)이고, 각 원소가 최댓값이 되는 부분 배열 수를 단조 스택으로 센다
        # 시간 복잡도: O(n)
        def sum_of_max(arr: List[int]) -> int:
            total = 0
            stack = []  # 값이 감소하는 순서의 인덱스
            for i, x in enumerate(arr + [math.inf]):
                # 같은 값은 왼쪽은 더 큰 값까지, 오른쪽은 같거나 큰 값까지로 경계를 잡아 중복 없이 센다
                while stack and arr[stack[-1]] <= x:
                    j = stack.pop()
                    left = stack[-1] if stack else -1
                    total += arr[j] * (j - left) * (i - j)
                stack.append(i)
            return total

        # 부호를 뒤집으면 최댓값의 합이 -(최솟값의 합)이 된다
        return sum_of_max(nums) + sum_of_max([-x for x in nums])
